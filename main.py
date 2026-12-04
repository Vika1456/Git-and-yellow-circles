import sys
import random
from PyQt6 import QtWidgets
from PyQt6.QtGui import QPainter, QColor
from PyQt6.QtWidgets import QWidget, QPushButton
from ui_form import Ui_MainWindow

class Canvas(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.circles = []

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        for x, y, r, color in self.circles:
            painter.setBrush(color)
            painter.drawEllipse(x - r, y - r, r * 2, r * 2)

    def add_circle(self):
        r = random.randint(5, 50)
        x = random.randint(r, self.width() - r) if self.width() > r * 2 else r
        y = random.randint(r, self.height() - r) if self.height() > r * 2 else r

        color = QColor(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        
        self.circles.append((x, y, r, color))
        self.update()

class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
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
