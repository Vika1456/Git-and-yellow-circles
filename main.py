import sys
import random
from PyQt6 import QtWidgets, uic
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtWidgets import QWidget, QPushButton

class Canvas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.circles = []

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setBrush(QColor(255, 255, 0))
        
        for x, y, r in self.circles:
            painter.drawEllipse(x - r, y - r, r * 2, r * 2)

    def add_circle(self):
        r = random.randint(5, 50)
        x = random.randint(r, self.width() - r) if self.width() > r * 2 else r
        y = random.randint(r, self.height() - r) if self.height() > r * 2 else r
        
        self.circles.append((x, y, r))
        self.update()

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi('UI.ui', self)

        self.canvas = Canvas(self)
        layout = self.centralwidget.layout()
        layout.replaceWidget(self.drawArea, self.canvas)
        self.drawArea.deleteLater()
        self.btnAdd.clicked.connect(self.canvas.add_circle)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
