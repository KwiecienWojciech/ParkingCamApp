import cv2
import numpy as np

from PySide6.QtCore import QThread, Signal

from backend.plate_detector import PlateDetector
from backend.ocr_service import OCRService
from backend.tracker_service import TrackerService


class VideoWorker(QThread):
    change_pixmap_signal = Signal(np.ndarray)
    new_plate_signal = Signal(str)

    def __init__(self):
        super().__init__()

        self._run_flag = True

        self.paused = True

        # PERFORMANCE BOOST
        self.frame_counter = 0

        self.detector = PlateDetector(
            "models/license_plate_detector.pt"
        )

        self.ocr = OCRService()

        self.tracker = TrackerService()

    def start_processing(self):
        self.paused = False

    def stop_processing(self):
        self.paused = True

    def run(self):
        cap = cv2.VideoCapture(0)

        # CAMERA WARMUP
        for _ in range(20):
            cap.read()

        while self._run_flag:
            ret, frame = cap.read()

            if not ret:
                continue

            self.frame_counter += 1

            if self.paused:
                self.change_pixmap_signal.emit(frame)
                continue

            results = self.detector.detect_and_track(frame)

            if (
                results[0].boxes is not None and
                results[0].boxes.id is not None
            ):

                boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)

                ids = results[0].boxes.id.cpu().numpy().astype(int)

                for box, obj_id in zip(boxes, ids):

                    x1, y1, x2, y2 = box

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 210, 255),
                        2
                    )

                    plate_crop = frame[y1:y2, x1:x2]

                    if plate_crop.size > 0:

                        plate = None

                        # OCR ONLY EVERY 5 FRAMES
                        if self.frame_counter % 5 == 0:

                            plate = self.ocr.read_plate(
                                plate_crop
                            )

                        if plate:
                            self.tracker.update(
                                obj_id,
                                plate
                            )

            finalized_plates = self.tracker.get_finished_plates()

            for plate in finalized_plates:
                self.new_plate_signal.emit(plate)

            self.change_pixmap_signal.emit(frame)

        cap.release()

    def stop(self):
        self._run_flag = False
        self.wait()