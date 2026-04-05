"Nama:Nayla Anugerah Nisa"
"NIM:F1D02310020"


import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QComboBox, QMessageBox,
    QHBoxLayout, QFrame
)
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtCore import Qt


class Kalkulator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kalkulator")
        self.resize(380, 450)

        # ===== STYLE =====
        self.setStyleSheet("""
            QWidget {
                background-color: #f3f4f6;
                font-family: Segoe UI;
                font-size: 14px;
            }

            QFrame#card {
                background: white;
                border-radius: 12px;
                padding: 15px;
            }

            QFrame#header {
                background-color: #2f3e4e;
                border-top-left-radius: 12px;
                border-top-right-radius: 12px;
                padding: 10px;
            }

            QLabel#title {
                color: white;
                font-weight: bold;
                background: transparent;
                padding: 6px 8px;
            }

            QLabel#fieldLabel {
                background: transparent;
                color: #374151;
                padding: 6px 0 4px 0;
            }

            QLineEdit {
                padding: 10px;
                border: 1.5px solid #d1d5db;
                border-radius: 6px;
                background: white;
            }

            QLineEdit:focus {
                border: 1.5px solid #3b82f6;
                outline: none;
            }

            QComboBox {
                padding: 8px;
                border-radius: 6px;
                border: 1.5px solid #d1d5db;
                background: white;
            }

            QComboBox:focus, QComboBox:pressed {
                border: 1.5px solid #3b82f6;
            }

            QPushButton {
                padding: 10px;
                border-radius: 6px;
                font-weight: bold;
            }

            QPushButton#hitung {
                background-color: #bdc3c7;
                color: white;
            }

            QPushButton#clear {
                background-color: #e74c3c;
                color: white;
            }

            QPushButton:disabled {
                background-color: #bdc3c7;
            }

            QLabel#error {
                color: red;
                font-size: 12px;
            }

            QLabel#footer {
                color: red;
                font-size: 12px;
            }

            QLabel#hasil {
                background: #ecf0f1;
                padding: 12px;
                border-radius: 6px;
            }
        """)

        # ===== HEADER =====
        header = QFrame()
        header.setObjectName("header")

        title = QLabel("🧮 Kalkulator")
        title.setObjectName("title")

        headerLayout = QHBoxLayout()
        headerLayout.addWidget(title)
        headerLayout.addStretch()
        header.setLayout(headerLayout)

        # ===== CARD =====
        card = QFrame()
        card.setObjectName("card")

        layout = QVBoxLayout()

        # Input 1
        lbl1 = QLabel("Angka Pertama")
        lbl1.setObjectName("fieldLabel")
        layout.addWidget(lbl1)
        self.input1 = QLineEdit("25")
        layout.addWidget(self.input1)

        # Operasi
        lblOp = QLabel("Operasi")
        lblOp.setObjectName("fieldLabel")
        layout.addWidget(lblOp)
        self.operasi = QComboBox()
        self.operasi.addItems(["+ Tambah", "- Kurang", "× Kali", "÷ Bagi"])
        layout.addWidget(self.operasi)

        # Input 2
        lbl2 = QLabel("Angka Kedua")
        lbl2.setObjectName("fieldLabel")
        layout.addWidget(lbl2)
        self.input2 = QLineEdit("abc")
        layout.addWidget(self.input2)

        # Error
        self.errorLabel = QLabel("")
        self.errorLabel.setObjectName("error")
        layout.addWidget(self.errorLabel)

        # Button
        btnLayout = QHBoxLayout()

        self.btnHitung = QPushButton("Hitung (Enter)")
        self.btnHitung.setObjectName("hitung")
        self.btnHitung.setEnabled(False)

        self.btnClear = QPushButton("Clear (Esc)")
        self.btnClear.setObjectName("clear")

        btnLayout.addWidget(self.btnHitung)
        btnLayout.addWidget(self.btnClear)

        layout.addLayout(btnLayout)

        # Hasil
        self.hasilLabel = QLabel("Hasil: —")
        self.hasilLabel.setObjectName("hasil")
        self.hasilLabel.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.hasilLabel)

        # Footer
        self.footer = QLabel("")
        self.footer.setObjectName("footer")
        layout.addWidget(self.footer)

        card.setLayout(layout)

        # MAIN LAYOUT
        mainLayout = QVBoxLayout()
        mainLayout.addWidget(header)
        mainLayout.addWidget(card)
        self.setLayout(mainLayout)

        # SIGNAL
        self.input1.textChanged.connect(self.validasi)
        self.input2.textChanged.connect(self.validasi)
        self.btnHitung.clicked.connect(self.hitung)
        self.btnClear.clicked.connect(self.clear)

        # Shortcut
        QShortcut(QKeySequence("Return"), self, self.hitung)
        QShortcut(QKeySequence("Escape"), self, self.clear)

        # Jalankan validasi awal
        self.validasi()

    def isAngka(self, text):
        try:
            float(text)
            return True
        except:
            return False

    def validasi(self):
        valid1 = self.isAngka(self.input1.text())
        valid2 = self.isAngka(self.input2.text())

        self.input1.setStyleSheet("" if valid1 else "border:2px solid red")
        self.input2.setStyleSheet("" if valid2 else "border:2px solid red")

        if not valid1 or not valid2:
            self.errorLabel.setText("⚠ Input harus berupa angka")
            self.footer.setText("⚠ Input tidak valid — tombol Hitung dinonaktifkan")
            self.btnHitung.setEnabled(False)
        else:
            self.errorLabel.setText("")
            self.footer.setText("")
            self.btnHitung.setEnabled(True)

    def hitung(self):
        if not self.btnHitung.isEnabled():
            return

        a = float(self.input1.text())
        b = float(self.input2.text())
        op = self.operasi.currentIndex()

        try:
            if op == 0:
                hasil = a + b
            elif op == 1:
                hasil = a - b
            elif op == 2:
                hasil = a * b
            elif op == 3:
                if b == 0:
                    raise ZeroDivisionError
                hasil = a / b

            self.hasilLabel.setText(f"Hasil: {hasil}")

        except ZeroDivisionError:
            self.hasilLabel.setText("⚠ Tidak bisa dibagi 0")

    def clear(self):
        self.input1.clear()
        self.input2.clear()
        self.hasilLabel.setText("Hasil: —")
        self.errorLabel.setText("")
        self.footer.setText("")
        self.btnHitung.setEnabled(False)

    def closeEvent(self, event):
        reply = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin keluar?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Kalkulator()
    window.show()
    sys.exit(app.exec())
