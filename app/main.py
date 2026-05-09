import sys

from PySide6.QtWidgets import QApplication

from frontend.window import ModernParkingApp
from backend.video_worker import VideoWorker


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = ModernParkingApp()

    worker = VideoWorker()

    window.set_worker(worker)

    window.show()

    sys.exit(app.exec())