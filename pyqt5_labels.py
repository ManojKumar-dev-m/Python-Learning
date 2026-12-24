# PyQt5 Labels    --- Graphical User Interface

import sys            # System
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My First Cool GUI")
        self.setGeometry(1300, 100, 500, 300)              #x, y, width, height
        self.setWindowIcon(QIcon("shield.png"))
        
        label = QLabel("Hello", self)
        label.setFont(QFont("Robot", 25))
        label.setGeometry(0,0,500,100)
        label.setStyleSheet(
            "color: #292929;"
            "background-color: #6fdcf7;"
            "font-weight: bold;"
            )
        
        # label.setAlignment(Qt.AlignTop)     # Vertically Top
        # label.setAlignment(Qt.AlignVCenter)   # Vertically Center 
        # label.setAlignment(Qt.AlignHCenter)   # Horizontally Center 
        # label.setAlignment(Qt.AlignRight)     # Horizontally Right
        # label.setAlignment(Qt.AlignLeft)     # Horizontally Left
        # label.setAlignment(Qt.AlignCenter)  # Center 
        label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)
    
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())    

if __name__ == '__main__':
    main()
