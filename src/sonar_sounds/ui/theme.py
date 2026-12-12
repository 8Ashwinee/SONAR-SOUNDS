
APP_STYLE = """
QMainWindow, QWidget {
    background-color: #111318;
    color: #E8EAF0;
    font-family: "Segoe UI";
    font-size: 10pt;
}

#sidebar {
    background-color: #171B22;
    border-right: 1px solid #252B36;
}

#logo {
    color: #F1F3F5;
    font-size: 27pt;
    font-weight: 700;
}

#subtitle {
    color: #87909E;
    font-size: 9pt;
}

#navButton {
    background: transparent;
    color: #AAB2BF;
    text-align: left;
    padding: 12px;
    border: none;
    border-radius: 5px;
}

#navButton:hover {
    background-color: #252B36;
    color: white;
}

#heading {
    color: #F1F3F5;
    font-size: 22pt;
    font-weight: 600;
}

#description, #trackCount {
    color: #87909E;
}

#importButton {
    background-color: #2685E8;
    color: white;
    border: none;
    padding: 10px 16px;
    border-radius: 5px;
    font-weight: 600;
}

#importButton:hover {
    background-color: #4098F0;
}

#library {
    background-color: #171B22;
    border: 1px solid #252B36;
    border-radius: 6px;
    gridline-color: transparent;
    selection-background-color: #203C5C;
}

#library::item {
    padding: 10px;
    border-bottom: 1px solid #252B36;
}

#library::item:selected {
    background-color: #203C5C;
    color: white;
}

QHeaderView::section {
    background-color: #171B22;
    color: #87909E;
    border: none;
    border-bottom: 1px solid #252B36;
    padding: 12px;
    font-weight: 600;
}

#playerBar {
    background-color: #1A1E26;
    border: 1px solid #252B36;
    border-radius: 6px;
    padding: 8px;
}

#trackLabel {
    color: #F1F3F5;
}

#controlButton {
    background-color: #252B36;
    color: white;
    border: none;
    border-radius: 5px;
    min-width: 38px;
    min-height: 36px;
}

#controlButton:hover {
    background-color: #2685E8;
}

QSlider::groove:horizontal {
    background: #303744;
    height: 4px;
    border-radius: 2px;
}

QSlider::handle:horizontal {
    background: #2685E8;
    width: 12px;
    margin: -5px 0;
    border-radius: 6px;
}
"""
