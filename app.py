import sys
from PyQt5.QtWidgets import QApplication, QMainWindow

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
        self.setGeometry(00,00,500,500)#(x,y,widht,height)
        #x: distance from left edge
        #y: distance from the top of your screen


def main():
    app = QApplication(sys.argv) # Creates the main application and passes in an y command line arguments
    window = MainWindow() # Instantiate our main window
    window.show() #Make the window visible

    # Starts the application loop. The program will keep running until you close the window
    sys.exit(app.exec_()) 


if __name__ == "__main__": 
    main()