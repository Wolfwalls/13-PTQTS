import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel # added Qlabel
from PyQt5.QtGui import QIcon, QFont # added QFont
from PyQt5.QtCore import Qt # added for text alignment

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
        self.setGeometry(100,100,500,500)#(x,y,widht,height)
        #x: distance from left edge
        #y: distance from the top of your screen
        self.setWindowIcon(QIcon("Images/Guest V1.png"))
        #added - Label:
        self.label = QLabel("Knockofftrakill", self)
        #added - change label font:
        self.label.setFont(QFont("Arial", 40))
        #added - placing label:
        self.label.setGeometry(0,0,500,100)
        self.label.setStyleSheet(
            "color: rgb(125, 0, 0); " # can write color names, hex-codes, and rgb(Red, Green, Blue)
            "background-color: #87CEFA"
            "font-weight: bold; "
            "font-style: italic;"
            "text-decoration: underline;"
        )
        self.label.setAlignment(Qt.AlignCenter)


def main():
    app = QApplication(sys.argv) # Creates the main application and passes in an y command line arguments
    window = MainWindow() # Instantiate our main window
    window.show() #Make the window visible
    # Starts the application loop. The program will keep running until you close the window
    sys.exit(app.exec_()) 


if __name__ == "__main__": 
    main()