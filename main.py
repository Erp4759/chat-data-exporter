#!/usr/bin/env python3
"""
WhatsApp & Telegram Contact Parser
A fast, accurate tool for extracting contact information from websites
"""
import sys
from PyQt6 import QtWidgets
from src.gui import MainWindow


def main():
    """Main application entry point"""
    app = QtWidgets.QApplication(sys.argv)
    app.setApplicationName("WhatsApp/Telegram Parser")
    app.setOrganizationName("Parser Tools")
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == '__main__':
    main()
