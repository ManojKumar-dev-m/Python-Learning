# pyQt5 Check Box

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QCheckBox
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(1200, 200, 500, 500)
        self.checkbox = QCheckBox("Do You like parotta?", self)
        self.initUI()
        
    def initUI(self):
        self.checkbox.setGeometry(10, 0, 500, 100)
        self.checkbox.setStyleSheet(
            "font-size: 20px;"                   
            "font-family: Roboto;"
        )
        # self.checkbox.setChecked(True)
        self.checkbox.stateChanged.connect(self.checkbox_change)
        
    def checkbox_change(self, state):
        # print("You like parotta !")
        # print(state)
        
        # if state == 0:
        #     print("You dont like parotta !")
        # elif state == 2:
        #     print("You like parotta !")
        
        if state == Qt.Checked:
            print("You like parotta !")
        else:
            print("You dont like parotta")
        
    
def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    app.exit(app.exec_())
    
if __name__ == '__main__':
    main()