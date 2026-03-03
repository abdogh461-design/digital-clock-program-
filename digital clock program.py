import sys
from datetime import datetime
from PyQt5.QtCore import Qt,QTime,QTimer
from PyQt5.QtGui import QIcon,QFont,QFontDatabase
from PyQt5.QtWidgets import QWidget,QVBoxLayout
from PyQt5.QtWidgets import QApplication,QLabel,QMainWindow
class MainWindow(QMainWindow,QLabel):
    def __init__(self):
        super().__init__()
        self.label=QLabel(self)
        self.timer=QTimer(self)
        self.initUI()

    def initUI(self):
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)
        self.setWindowTitle("Digital clock program")
        self.setGeometry(100,150,150,100)
        self.setWindowIcon(QIcon("clock.webp"))
        central = QWidget()
        layout = QVBoxLayout(central)
        self.setCentralWidget(central)
        self.label.setStyleSheet("font-size: 50px;"
                                 "font-weight: bold;"
                                 "color:#26ff00;"
                                 "background: Black;")
        font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        my_font = QFont(font_family, 150)
        self.label.setFont(my_font)
        central.setLayout(layout)
        layout.addWidget(self.label)
        layout.addWidget(self.label)

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.label.setText(current_time)
        
def main():
        app=QApplication(sys.argv)
        window=MainWindow()
        window.show()
        sys.exit(app.exec_())
if __name__=="__main__":
    main()