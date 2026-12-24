# PyQt5 Layout

import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(1200, 200, 500, 500)
        self.initUI()
        
    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        label1 = QLabel("#1", self)
        label2 = QLabel("#2", self)
        label3 = QLabel("#3", self)
        label4 = QLabel("#4", self)
        label5 = QLabel("#5", self)
        
        label1.setStyleSheet("background-color: red;")
        label2.setStyleSheet("background-color: green;")
        label3.setStyleSheet("background-color: blue;")
        label4.setStyleSheet("background-color: yellow;")
        label5.setStyleSheet("background-color: orange;")
        
        # Vbox = QVBoxLayout()
        
        # Vbox.addWidget(label1)
        # Vbox.addWidget(label2)
        # Vbox.addWidget(label3)
        # Vbox.addWidget(label4)
        # Vbox.addWidget(label5)
        
        # central_widget.setLayout(Vbox)
        
        
        # Hbox = QHBoxLayout()
        
        # Hbox.addWidget(label1)
        # Hbox.addWidget(label2)
        # Hbox.addWidget(label3)
        # Hbox.addWidget(label4)
        # Hbox.addWidget(label5)
        
        # central_widget.setLayout(Hbox)
        
        
        grid = QGridLayout()
        
        grid.addWidget(label1, 0, 0)
        grid.addWidget(label2, 0, 1)
        grid.addWidget(label3, 1, 0)
        grid.addWidget(label4, 1, 1)
        grid.addWidget(label5, 1, 2)
        
        central_widget.setLayout(grid)
        
def main(): 
    app = QApplication(sys.argv)
    window  = MainWindow()
    window.show()
    sys.exit(app.exec_())
    
if __name__ == '__main__':
    main()