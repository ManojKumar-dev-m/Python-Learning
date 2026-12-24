# PyQt5 Introduction    --- Graphical User Interface

import sys            # System
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My First Cool GUI")
        self.setGeometry(1300, 100, 400, 300)              #x, y, width, height
        self.setWindowIcon(QIcon("shield.png"))
    
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())    

if __name__ == '__main__':
    main()
