# PyQt5 Radio Buttons

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QRadioButton, QButtonGroup

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(1200, 200, 500, 500)
        self.radio1 = QRadioButton("Visa", self)
        self.radio2 = QRadioButton("Master Card", self)
        self.radio3 = QRadioButton("Gift Card", self)
        self.radio4 = QRadioButton("UPI", self)
        self.radio5 = QRadioButton("Internet Banking", self)
        self.radio6 = QRadioButton("Debit Card", self)
        self.radio7 = QRadioButton("IN - Store", self)
        self.radio8 = QRadioButton("Online", self)
        
        self.button_group1 = QButtonGroup(self)
        self.button_group2 = QButtonGroup(self)
        self.initUI()
        
    def initUI(self):
        self.radio1.setGeometry(15, 0, 300, 50)
        self.radio2.setGeometry(15, 50, 300, 50)
        self.radio3.setGeometry(15, 100, 300, 50)
        self.radio4.setGeometry(15, 150, 300, 50)
        self.radio5.setGeometry(15, 200, 300, 50)
        self.radio6.setGeometry(15, 250, 300, 50)
        self.radio7.setGeometry(15, 300, 300, 50)
        self.radio8.setGeometry(15, 350, 300, 50)
        
        self.setStyleSheet(
            "font-size: 30px;"
            "font-family: Roboto;"
            # "padding: 10px;"
        )
        
        self.button_group1.addButton(self.radio1)
        self.button_group1.addButton(self.radio2)
        self.button_group1.addButton(self.radio3)
        self.button_group1.addButton(self.radio4)
        self.button_group1.addButton(self.radio5)
        self.button_group1.addButton(self.radio6)
        self.button_group2.addButton(self.radio7)
        self.button_group2.addButton(self.radio8)
        
        self.radio1.toggled.connect(self.radio_button_changed)
        self.radio2.toggled.connect(self.radio_button_changed)
        self.radio3.toggled.connect(self.radio_button_changed)
        self.radio4.toggled.connect(self.radio_button_changed)
        self.radio5.toggled.connect(self.radio_button_changed)
        self.radio6.toggled.connect(self.radio_button_changed)
        self.radio7.toggled.connect(self.radio_button_changed)
        self.radio8.toggled.connect(self.radio_button_changed)
        
    def radio_button_changed(self):
        radio_button = self.sender()
        if radio_button.isChecked():
            print(f"{radio_button.text()} is selected")
        
    
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())
    
if __name__ == "__main__":
    main()