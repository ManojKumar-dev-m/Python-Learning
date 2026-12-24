# PyQt5 LineEdit

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLineEdit, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(1200, 200, 500, 500)
        self.line_edit = QLineEdit(self)
        self.push_button = QPushButton("Submit", self)
        self.initUI()
        
    def initUI(self):
        self.line_edit.setGeometry(20, 20, 200, 50)
        self.push_button.setGeometry(230, 20, 150, 50)
        self.push_button.setStyleSheet(
            "font-size: 20px;"
            "font-family: Roboto;"
        )
        self.line_edit.setStyleSheet(
            "font-size: 20px;"
            "font-family: Roboto;"
        )
        
        self.line_edit.setPlaceholderText("Enter Your Name")
        
        self.push_button.clicked.connect(self.submit)
        
    def submit(self):
        text = self.line_edit.text()
        print(f"Hello {text}")
    
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
    
if __name__ == "__main__":
    main()