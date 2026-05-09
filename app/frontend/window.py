import cv2
import numpy as np

from datetime import datetime

from PySide6.QtCore import Qt, Slot
from PySide6.QtGui import QImage, QPixmap, QColor
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QFrame,
    QPushButton,
    QGraphicsDropShadowEffect,
    QProgressBar
)

from frontend.styles import STYLE_SHEET


class ModernParkingApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.max_spaces = 30
        self.seen_plates = set()

        self.setWindowTitle("Visionary Parking AI")
        self.resize(1300, 900)
        self.setStyleSheet(STYLE_SHEET)

        self.init_ui()

    def set_worker(self, worker):
        self.worker = worker

        self.worker.change_pixmap_signal.connect(self.update_video)
        self.worker.new_plate_signal.connect(self.add_entry)

        self.worker.start()

    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(25)

        left_side = QVBoxLayout()

        cam_container = QFrame()
        cam_container.setObjectName("KameraFrame")
        cam_container.setFixedSize(840, 580)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(30)
        shadow.setColor(QColor(0, 210, 255, 60))
        cam_container.setGraphicsEffect(shadow)

        cam_layout = QVBoxLayout(cam_container)

        self.video_label = QLabel()
        self.video_label.setAlignment(Qt.AlignCenter)

        cam_layout.addWidget(self.video_label)

        left_side.addWidget(cam_container)

        btn_layout = QHBoxLayout()

        self.btn_start = QPushButton("▶ START SCAN")
        self.btn_start.setObjectName("ActionBtn")

        # NEW
        self.btn_stop = QPushButton("⏹ STOP SCAN")
        self.btn_stop.setObjectName("ResetBtn")

        self.btn_clear = QPushButton("🗑️ RESET LOG")
        self.btn_clear.setObjectName("ResetBtn")

        self.btn_start.clicked.connect(self.start_scan)

        # NEW
        self.btn_stop.clicked.connect(self.stop_scan)

        self.btn_clear.clicked.connect(self.clear_table)

        btn_layout.addWidget(self.btn_start)

        # NEW
        btn_layout.addWidget(self.btn_stop)

        btn_layout.addWidget(self.btn_clear)

        left_side.addLayout(btn_layout)

        main_layout.addLayout(left_side, 2)

        right_side = QVBoxLayout()

        stat_card = QFrame()
        stat_card.setObjectName("MainCard")

        stat_v = QVBoxLayout(stat_card)
        stat_v.setContentsMargins(20, 20, 20, 20)

        lbl_occ_title = QLabel("PARKING OCCUPANCY")
        lbl_occ_title.setObjectName("StatDesc")

        self.lbl_count = QLabel(f"0 / {self.max_spaces}")
        self.lbl_count.setObjectName("StatValue")

        self.pbar = QProgressBar()
        self.pbar.setRange(0, self.max_spaces)
        self.pbar.setValue(0)

        stat_v.addWidget(lbl_occ_title)
        stat_v.addWidget(self.lbl_count)
        stat_v.addWidget(self.pbar)

        right_side.addWidget(stat_card)

        table_card = QFrame()
        table_card.setObjectName("MainCard")

        table_v = QVBoxLayout(table_card)

        table_header = QLabel("⚡ LIVE ACTIVITY LOG")
        table_header.setObjectName("Title")

        self.table = QTableWidget(0, 2)
        self.table.setHorizontalHeaderLabels(["TIME", "PLATE"])

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)

        table_v.addWidget(table_header)
        table_v.addWidget(self.table)

        right_side.addWidget(table_card)

        main_layout.addLayout(right_side, 1)

    def start_scan(self):
        if hasattr(self, "worker"):
            self.worker.start_processing()

    # NEW
    def stop_scan(self):
        if hasattr(self, "worker"):
            self.worker.stop_processing()

    @Slot(np.ndarray)
    def update_video(self, frame):
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        h, w, ch = frame.shape

        img = QImage(
            frame.data,
            w,
            h,
            ch * w,
            QImage.Format_RGB888
        )

        pix = QPixmap.fromImage(img).scaled(
            820,
            560,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )

        self.video_label.setPixmap(pix)

    @Slot(str)
    def add_entry(self, plate):
        if plate not in self.seen_plates:
            self.seen_plates.add(plate)

            self.table.insertRow(0)

            self.table.setItem(
                0,
                0,
                QTableWidgetItem(datetime.now().strftime("%H:%M:%S"))
            )

            self.table.setItem(
                0,
                1,
                QTableWidgetItem(plate)
            )

            count = len(self.seen_plates)

            self.lbl_count.setText(f"{count} / {self.max_spaces}")

            self.pbar.setValue(count)

            if count >= self.max_spaces:
                self.pbar.setStyleSheet(
                    "QProgressBar::chunk { background-color: #f85149; }"
                )

    def clear_table(self):
        self.table.setRowCount(0)

        self.seen_plates.clear()

        self.lbl_count.setText(f"0 / {self.max_spaces}")

        self.pbar.setValue(0)

        self.pbar.setStyleSheet("")

    def closeEvent(self, event):
        if hasattr(self, "worker"):
            self.worker.stop()

        event.accept()