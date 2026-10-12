class StyleSheet:
    #constantes
    BACKGROUND = "#313338"
    SIDEBAR = "#2B2D31"
    SURFACE = "#383A40"
    SURFACE_HOVER = "#404249"
    SURFACE_ACTIVE = "#43458B"

    ACCENT = "#5865F2"
    ACCENT_HOVER = "#4752C4"

    TEXT = "#F2F3F5"
    TEXT_SECONDARY = "#B5BAC1"
    TEXT_MUTED = "#949BA4"

    BORDER = "#25262A"
    SUCCESS = "#23A559"
    DANGER = "#F23F43"

    MAIN = """
    /* =========================
        GLOBAL
    ========================= */

    * {
        font-family: "Segoe UI", "Inter", sans-serif;
        font-size: 13px;
        outline: none;
    }

    QWidget {
        background-color: #313338;
        color: #F2F3F5;
        border: none;
    }

    QMainWindow, QDialog {
        background-color: #313338;
    }

    QWidget#sidebar {
        background-color: #2B2D31;
    }

    QWidget#panel {
        background-color: #2B2D31;
        border-radius: 8px;
    }

    QWidget#card {
        background-color: #383A40;
        border-radius: 8px;
    }

    /* =========================
        LABELS
    ========================= */

    QLabel {
        background-color: transparent;
        color: #F2F3F5;
        padding: 0;
    }

    QLabel#title {
        font-size: 22px;
        font-weight: 700;
        color: #FFFFFF;
    }

    QLabel#heading {
        font-size: 16px;
        font-weight: 600;
        color: #FFFFFF;
    }

    QLabel#subtitle {
        font-size: 13px;
        color: #B5BAC1;
    }

    QLabel#muted {
        color: #949BA4;
    }

    /* =========================
        BUTTONS
    ========================= */

    QPushButton {
        background-color: #383A40;
        color: #F2F3F5;
        border: none;
        border-radius: 5px;
        padding: 9px 16px;
        font-weight: 500;
    }

    QPushButton:hover {
        background-color: #404249;
    }

    QPushButton:pressed {
        background-color: #292B2F;
    }

    QPushButton:disabled {
        background-color: #35373C;
        color: #72767D;
    }

    QPushButton#primary {
        background-color: #5865F2;
        color: #FFFFFF;
        font-weight: 600;
    }

    QPushButton#primary:hover {
        background-color: #4752C4;
    }

    QPushButton#primary:pressed {
        background-color: #3C45A5;
    }

    QPushButton#secondary {
        background-color: #4E5058;
        color: #FFFFFF;
    }

    QPushButton#secondary:hover {
        background-color: #6D6F78;
    }

    QPushButton#danger {
        background-color: #DA373C;
        color: #FFFFFF;
    }

    QPushButton#danger:hover {
        background-color: #A1282C;
    }

    QPushButton#success {
        background-color: #248046;
        color: #FFFFFF;
    }

    QPushButton#success:hover {
        background-color: #1A6334;
    }

    QPushButton#icon {
        background-color: transparent;
        border-radius: 5px;
        padding: 6px;
    }

    QPushButton#icon:hover {
        background-color: #404249;
    }

    QPushButton#nav {
        background-color: transparent;
        color: #B5BAC1;
        text-align: left;
        padding: 10px 12px;
        border-radius: 5px;
    }

    QPushButton#nav:hover {
        background-color: #35373C;
        color: #FFFFFF;
    }

    QPushButton#nav:checked {
        background-color: #404249;
        color: #FFFFFF;
    }

    /* =========================
        INPUTS
    ========================= */

    QLineEdit, QTextEdit, QPlainTextEdit {
        background-color: #1E1F22;
        color: #DBDEE1;
        border: 1px solid transparent;
        border-radius: 6px;
        padding: 10px 12px;
        selection-background-color: #5865F2;
        selection-color: #FFFFFF;
    }

    QLineEdit:hover, QTextEdit:hover {
        border-color: #4E5058;
    }

    QLineEdit:focus,
    QTextEdit:focus,
    QPlainTextEdit:focus {
        border: 1px solid #5865F2;
    }

    QLineEdit:disabled,
    QTextEdit:disabled {
        color: #72767D;
        background-color: #2B2D31;
    }

    /* =========================
        COMBOBOX
    ========================= */

    QComboBox {
        background-color: #1E1F22;
        color: #DBDEE1;
        border: 1px solid transparent;
        border-radius: 5px;
        padding: 9px 12px;
        min-height: 18px;
    }

    QComboBox:hover {
        border-color: #4E5058;
    }

    QComboBox:focus {
        border-color: #5865F2;
    }

    QComboBox::drop-down {
        width: 28px;
        border: none;
        background: transparent;
    }

    QComboBox QAbstractItemView {
        background-color: #232428;
        color: #DBDEE1;
        border: 1px solid #1E1F22;
        border-radius: 5px;
        padding: 4px;
        selection-background-color: #404249;
        selection-color: #FFFFFF;
        outline: none;
    }

    /* =========================
        CHECKBOX / RADIO
    ========================= */

    QCheckBox, QRadioButton {
        background-color: transparent;
        color: #DBDEE1;
        spacing: 9px;
    }

    QCheckBox::indicator {
        width: 17px;
        height: 17px;
        border-radius: 4px;
        border: 1px solid #6D6F78;
        background-color: #1E1F22;
    }

    QCheckBox::indicator:hover {
        border-color: #5865F2;
    }

    QCheckBox::indicator:checked {
        background-color: #5865F2;
        border-color: #5865F2;
    }

    QRadioButton::indicator {
        width: 17px;
        height: 17px;
        border-radius: 9px;
        border: 2px solid #6D6F78;
        background-color: #1E1F22;
    }

    QRadioButton::indicator:checked {
        border: 5px solid #5865F2;
        background-color: #FFFFFF;
    }

    /* =========================
        TABLES
    ========================= */

    QTableWidget, QTableView {
        background-color: #313338;
        alternate-background-color: #2E3035;
        color: #DBDEE1;
        border: none;
        gridline-color: #3F4147;
        selection-background-color: #404249;
        selection-color: #FFFFFF;
    }

    QTableWidget::item, QTableView::item {
        padding: 8px;
        border: none;
    }

    QHeaderView::section {
        background-color: #2B2D31;
        color: #B5BAC1;
        padding: 10px;
        border: none;
        font-weight: 600;
    }

    /* =========================
        LISTS / TREE
    ========================= */

    QListWidget, QTreeWidget, QTreeView {
        background-color: #2B2D31;
        color: #DBDEE1;
        border: none;
        outline: none;
    }

    QListWidget::item,
    QTreeWidget::item,
    QTreeView::item {
        padding: 8px;
        border-radius: 4px;
    }

    QListWidget::item:hover,
    QTreeWidget::item:hover,
    QTreeView::item:hover {
        background-color: #35373C;
    }

    QListWidget::item:selected,
    QTreeWidget::item:selected,
    QTreeView::item:selected {
        background-color: #404249;
        color: #FFFFFF;
    }

    /* =========================
        TABS
    ========================= */

    QTabWidget::pane {
        background-color: #313338;
        border: none;
        top: 0;
    }

    QTabBar::tab {
        background-color: transparent;
        color: #B5BAC1;
        padding: 10px 16px;
        margin-right: 4px;
        border-bottom: 2px solid transparent;
    }

    QTabBar::tab:hover {
        color: #FFFFFF;
        background-color: #35373C;
    }

    QTabBar::tab:selected {
        color: #FFFFFF;
        border-bottom: 2px solid #5865F2;
    }

    /* =========================
        SCROLLBARS
    ========================= */

    QScrollBar:vertical {
        background-color: transparent;
        width: 8px;
        margin: 2px;
        border: none;
    }

    QScrollBar::handle:vertical {
        background-color: #1A1B1E;
        min-height: 35px;
        border-radius: 4px;
    }

    QScrollBar::handle:vertical:hover {
        background-color: #4E5058;
    }

    QScrollBar::add-line:vertical,
    QScrollBar::sub-line:vertical {
        height: 0;
    }

    QScrollBar:horizontal {
        background-color: transparent;
        height: 8px;
        margin: 2px;
        border: none;
    }

    QScrollBar::handle:horizontal {
        background-color: #1A1B1E;
        min-width: 35px;
        border-radius: 4px;
    }

    QScrollBar::add-line:horizontal,
    QScrollBar::sub-line:horizontal {
        width: 0;
    }

    /* =========================
        MENU
    ========================= */

    QMenuBar {
        background-color: #2B2D31;
        color: #DBDEE1;
        padding: 4px;
    }

    QMenuBar::item {
        background-color: transparent;
        padding: 7px 10px;
        border-radius: 4px;
    }

    QMenuBar::item:selected {
        background-color: #404249;
    }

    QMenu {
        background-color: #232428;
        color: #DBDEE1;
        border: 1px solid #1E1F22;
        padding: 5px;
    }

    QMenu::item {
        padding: 8px 28px 8px 10px;
        border-radius: 3px;
    }

    QMenu::item:selected {
        background-color: #5865F2;
        color: #FFFFFF;
    }

    QMenu::separator {
        height: 1px;
        background-color: #3F4147;
        margin: 5px;
    }

    /* =========================
        TOOLBAR / STATUSBAR
    ========================= */

    QToolBar {
        background-color: #2B2D31;
        border: none;
        spacing: 6px;
        padding: 5px;
    }

    QToolButton {
        background-color: transparent;
        color: #DBDEE1;
        border-radius: 5px;
        padding: 7px;
    }

    QToolButton:hover {
        background-color: #404249;
    }

    QStatusBar {
        background-color: #232428;
        color: #B5BAC1;
        border-top: 1px solid #1E1F22;
    }

    /* =========================
        PROGRESS BAR
    ========================= */

    QProgressBar {
        background-color: #1E1F22;
        color: #FFFFFF;
        border: none;
        border-radius: 4px;
        text-align: center;
        min-height: 8px;
        max-height: 8px;
    }

    QProgressBar::chunk {
        background-color: #5865F2;
        border-radius: 4px;
    }

    /* =========================
        SLIDER
    ========================= */

    QSlider::groove:horizontal {
        height: 4px;
        background-color: #4E5058;
        border-radius: 2px;
    }

    QSlider::sub-page:horizontal {
        background-color: #5865F2;
        border-radius: 2px;
    }

    QSlider::handle:horizontal {
        background-color: #FFFFFF;
        width: 12px;
        height: 12px;
        margin: -4px 0;
        border-radius: 6px;
    }

    QSlider::handle:horizontal:hover {
        background-color: #DBDEE1;
    }

    /* =========================
        SPINBOX
    ========================= */

    QSpinBox, QDoubleSpinBox {
        background-color: #1E1F22;
        color: #DBDEE1;
        border: 1px solid transparent;
        border-radius: 5px;
        padding: 7px;
    }

    QSpinBox:focus, QDoubleSpinBox:focus {
        border-color: #5865F2;
    }

    /* =========================
        TOOLTIP
    ========================= */

    QToolTip {
        background-color: #111214;
        color: #F2F3F5;
        border: 1px solid #3F4147;
        padding: 6px 8px;
    }
    """
