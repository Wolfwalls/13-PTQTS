import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel 
from PyQt5.QtGui import QIcon, QFont, QPixmap #added QPixmap- loads and manages image file before it is placed. 
from PyQt5.QtCore import Qt 

"""
sys: This is a built-in Python module that provides access to variables and functions that interact with the Python interpreter.
PyQt5.QtWidgets: This module contains all the main GUI “widgets” such as buttons, labels, and windows.
QApplication: This class manages the GUI application itself.
QMainWindow: This class provides a main application window that you can customize.
"""

#Create a custom window:
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Knock-offtrakill")
        self.setGeometry(100,100,800,600)#(x,y,width,height)
        #x: distance from left edge
        #y: distance from the top of your screen
        self.setWindowIcon(QIcon("Images/Guest V1.png"))
        self.label = QLabel("Ultrakill", self)

        self.label.setFont(QFont("Comic Sans MS", 20))

        self.label.setGeometry(((self.width() - self.label.width()) //2)- 300,((self.height() - self.label.height()) // 2) - 200,500,100)
        self.label.setStyleSheet(
            "color: rgb(125, 0, 0); " # can write color names, hex-codes, and rgb(Red, Green, Blue)
            "background-color: #87CEFA"
            "font-weight: bold; "
            "font-style: italic;"
            "text-decoration: underline;"
        )

        self.picklabel = QLabel(self)
        self.picklabel.setGeometry(0, 0, 200, 200)
        self.pixmap = QPixmap("images/V1 background0.png")
        self.picklabel.setPixmap(self.pixmap)
        self.picklabel.setScaledContents(True)
        self.picklabel.setGeometry(((self.width() - self.picklabel.width()) //2)- 275,(self.height() - self.picklabel.height()) // 2, 150, 150)    


        self.label = QLabel("Hollow Knight", self)

        self.label.setFont(QFont("Comic Sans MS", 20))

        self.label.setGeometry(((self.width() - self.label.width()) //2),((self.height() - self.label.height()) // 2) - 200,500,100)
        self.label.setStyleSheet(
            "color: rgb(0, 0, 0); " # can write color names, hex-codes, and rgb(Red, Green, Blue)
            "background-color: #87CEFA"
            "font-weight: bold; "
            "font-style: italic;"
            "text-decoration: underline;"
        )
        self.picklabel = QLabel(self)
        self.picklabel.setGeometry(0, 0, 200, 200)
        self.pixmap = QPixmap("images/image result for tiso in pantheon.png")
        self.picklabel.setPixmap(self.pixmap)
        self.picklabel.setScaledContents(True)
        self.picklabel.setGeometry(((self.width() - self.picklabel.width()) //2) + 25,(self.height() - self.picklabel.height()) // 2, 200, 200) 

        self.label = QLabel("SilkSong", self)

        self.label.setFont(QFont("Comic Sans MS", 20))

        self.label.setGeometry(((self.width() - self.label.width()) //2) + 300,((self.height() - self.label.height()) // 2) - 200,500,100)
        self.label.setStyleSheet(
            "color: rgb(155, 0, 0); " # can write color names, hex-codes, and rgb(Red, Green, Blue)
            "background-color: #87CEFA"
            "font-weight: bold; "
            "font-style: italic;"
            "text-decoration: underline;"
        )

        self.picklabel = QLabel(self)
        self.picklabel.setGeometry(0, 0, 200, 200)
        self.pixmap = QPixmap("images/image (2).jpg")
        self.picklabel.setPixmap(self.pixmap)
        self.picklabel.setScaledContents(True)
        self.picklabel.setGeometry(((self.width() - self.picklabel.width()) //2) + 325,(self.height() - self.picklabel.height()) // 2, 150, 150)   

def main():
    app = QApplication(sys.argv) # Creates the main application and passes in an y command line arguments
    window = MainWindow() # Instantiate our main window
    window.show() #Make the window visible
    # Starts the application loop. The program will keep running until you close the window
    sys.exit(app.exec_()) 


if __name__ == "__main__": 
    main()