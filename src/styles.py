"""UI styling for modern adaptive interface"""

MODERN_STYLE = """
/* Buttons - always visible on any theme */
QPushButton {
    background-color: #0066cc;
    color: #ffffff;
    border: none;
    padding: 8px 16px;
    border-radius: 3px;
    min-height: 24px;
}

QPushButton:hover {
    background-color: #0052a3;
}

QPushButton:pressed {
    background-color: #003d7a;
}

QPushButton:disabled {
    background-color: palette(mid);
    color: palette(disabled-text);
}

/* Progress Bar */
QProgressBar {
    border: 1px solid palette(mid);
    border-radius: 3px;
    text-align: center;
}

QProgressBar::chunk {
    background-color: #0066cc;
}

/* Table Widget */
QTableWidget {
    border: 1px solid palette(mid);
    gridline-color: palette(mid);
}

QTableWidget::item:selected {
    background-color: palette(highlight);
    color: palette(highlighted-text);
}

QHeaderView::section {
    padding: 6px;
    border: 1px solid palette(mid);
}

/* Input Fields */
QLineEdit, QPlainTextEdit, QTextEdit {
    border: 1px solid palette(mid);
    border-radius: 3px;
    padding: 5px;
}

QLineEdit:focus, QPlainTextEdit:focus, QTextEdit:focus {
    border: 2px solid #0066cc;
}

/* Spin Box */
QSpinBox {
    border: 1px solid palette(mid);
    border-radius: 3px;
    padding: 5px;
}

/* Tab Widget */
QTabWidget::pane {
    border: 1px solid palette(mid);
}

QTabBar::tab {
    padding: 10px 20px;
    margin-right: 2px;
    border: 1px solid palette(mid);
    border-bottom: none;
}

QTabBar::tab:selected {
    border-bottom: 2px solid #0066cc;
}

/* Group Boxes */
QGroupBox {
    border: 1px solid palette(mid);
    border-radius: 3px;
    margin-top: 12px;
    padding-top: 8px;
}

/* Radio Buttons */
QRadioButton::indicator {
    width: 16px;
    height: 16px;
    border: 2px solid palette(mid);
    border-radius: 9px;
}

QRadioButton::indicator:checked {
    border: 2px solid #0066cc;
    background-color: #0066cc;
}

/* Checkboxes */
QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border: 2px solid palette(mid);
    border-radius: 2px;
}

QCheckBox::indicator:checked {
    background-color: #0066cc;
    border: 2px solid #0066cc;
}
"""
