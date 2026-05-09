STYLE_SHEET = """
QMainWindow {
    background-color: #0d1117;
}

QFrame#MainCard {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 20px;
}

QFrame#KameraFrame {
    background-color: #000000;
    border: 2px solid #00d2ff;
    border-radius: 25px;
}

QLabel#Title {
    color: #00d2ff;
    font-family: "Segoe UI", sans-serif;
    font-size: 20px;
    font-weight: bold;
}

QLabel#StatValue {
    color: #ffffff;
    font-family: "Segoe UI";
    font-size: 32px;
    font-weight: bold;
}

QLabel#StatDesc {
    color: #8b949e;
    font-size: 11px;
    text-transform: uppercase;
    font-weight: bold;
}

QProgressBar {
    background-color: #21262d;
    border: 1px solid #30363d;
    border-radius: 6px;
    text-align: center;
    color: transparent;
    height: 12px;
}

QProgressBar::chunk {
    background-color: qlineargradient(
        spread:pad,
        x1:0,
        y1:0,
        x2:1,
        y2:0,
        stop:0 #00d2ff,
        stop:1 #3a7bd5
    );
    border-radius: 5px;
}

QTableWidget {
    background-color: transparent;
    color: #c9d1d9;
    gridline-color: #30363d;
    border: none;
    font-size: 14px;
}

QHeaderView::section {
    background-color: #161b22;
    color: #8b949e;
    padding: 10px;
    font-weight: bold;
    border: none;
    border-bottom: 2px solid #00d2ff;
}

QPushButton#ActionBtn {
    background-color: #238636;
    color: white;
    border-radius: 10px;
    font-weight: bold;
    padding: 12px;
}

QPushButton#ActionBtn:hover {
    background-color: #2ea043;
}

QPushButton#ResetBtn {
    background-color: #21262d;
    color: #f85149;
    border: 1px solid #30363d;
    border-radius: 10px;
    font-weight: bold;
    padding: 12px;
}

QPushButton#ResetBtn:hover {
    background-color: #b62324;
    color: white;
}
"""