from PyQt6.QtWidgets import (
    QMainWindow, QFileDialog, QMessageBox,
    QToolBar, QStatusBar, QWidget,
    QVBoxLayout, QComboBox, QSplitter
)
from PyQt6.QtGui import QAction
from PyQt6.QtCore import Qt

from ui.editor import CodeTextEdit
from core.analyzer import Analyzer

# =========================
#  Main Window
# =========================
class CodeEditor(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("SpaghettiDecoder v0.1")
        self.setGeometry(200, 100, 1000, 650)

        self.current_file = None

        self._build_ui()

    # ---------- UI ----------
    def _build_ui(self):
        # --- Central widget ---
        central_widget = QWidget()
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

        # --- Toolbar ---
        toolbar = QToolBar("Main Toolbar")
        self.addToolBar(toolbar)

        open_action = QAction("Open", self)
        open_action.triggered.connect(self.open_file)

        #save_action = QAction("Save", self)
        #save_action.triggered.connect(self.save_file)

        toolbar.addAction(open_action)
        #toolbar.addAction(save_action)

        toolbar.addSeparator()

        # --- Language Combo ---
        self.language_combo = QComboBox()
        self.language_combo.addItems(["-- Code --", "Visual Basic", "SQL", "Python", "C#", "Java"])
        self.language_combo.currentTextChanged.connect(self.on_language_changed)

        toolbar.addWidget(self.language_combo)
        
        toolbar.addSeparator()

        go_action = QAction("Go", self)
        go_action.triggered.connect(self.go_action)
        toolbar.addAction(go_action)

        # --- Editor UP ---
        self.editorUp = CodeTextEdit()
        #main_layout.addWidget(self.editorUp)

        # --- Editor DOWN ---
        self.editorDown = CodeTextEdit()
        #main_layout.addWidget(self.editorDown)

        # --- Splitter ---
        splitter = QSplitter(Qt.Orientation.Vertical)
        splitter.addWidget(self.editorUp)
        splitter.addWidget(self.editorDown)

        main_layout.addWidget(splitter)

        # --- Status bar ---
        self.status = QStatusBar()
        self.setStatusBar(self.status)

    # ---------- Actions ----------
    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open file",
            "",
            "All Files (*);;SQL Files (*.sql);;Text Files (*.txt)"
        )

        if not file_path:
            return

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
                self.editorUp.setPlainText(content)

            self.current_file = file_path
            self.status.showMessage(f"Opened: {file_path}", 5000)
            self.setWindowTitle(f"Gōnavi Code Editor — {file_path}")

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def save_file(self):
        if self.current_file is None:
            file_path, _ = QFileDialog.getSaveFileName(
                self,
                "Save file",
                "",
                "All Files (*);;SQL Files (*.sql);;Text Files (*.txt)"
            )

            if not file_path:
                return

            self.current_file = file_path

        try:
            with open(self.current_file, "w", encoding="utf-8") as f:
                f.write(self.editor.toPlainText())

            self.status.showMessage(f"Saved: {self.current_file}", 5000)
            self.setWindowTitle(f"Gōnavi Code Editor — {self.current_file}")

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    # ---------- Language ----------
    def on_language_changed(self, language: str):
        self.status.showMessage(f"Language set to: {language}", 3000)
        # Aquí luego enchufas resaltado de sintaxis real

    def _auto_detect_language(self, file_path: str):
        if file_path.endswith(".sql"):
            self.language_combo.setCurrentText("SQL")
        elif file_path.endswith(".py"):
            self.language_combo.setCurrentText("Python")
        elif file_path.endswith(".cs"):
            self.language_combo.setCurrentText("C#")
        elif file_path.endswith(".java"):
            self.language_combo.setCurrentText("Java")
        else:
            self.language_combo.setCurrentText("Text")

    def go_action(self):
        language = self.language_combo.currentText()
        self.status.showMessage(f"'Go' action triggered for language: {language}", 5000)
        # Aquí luego enchufas la lógica real de decodificación
        if language == "SQL":
            sql_text = self.editorUp.toPlainText()
            formatted_sql = Analyzer.sql(sql_text)
            self.editorDown.setPlainText(formatted_sql)
        
