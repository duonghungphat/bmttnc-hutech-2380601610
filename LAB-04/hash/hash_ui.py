import sys
import hashlib
from Crypto.Hash import SHA3_256
from md5_hash import md5 as custom_md5
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QTextEdit,
    QLineEdit, QPushButton
)
from PyQt5.QtGui import QFont


class HashUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hash Algorithms Demo")
        self.resize(700, 500)

        central = QWidget(self)
        self.setCentralWidget(central)

        title = QLabel("HASH ALGORITHMS (MD5, SHA-256, SHA-3, BLAKE2)", central)
        title.setGeometry(65, 15, 580, 35)
        title.setFont(QFont("Arial", 14, QFont.Bold))

        QLabel("Input Text:", central).setGeometry(25, 65, 100, 25)
        self.txt_input = QLineEdit(central)
        self.txt_input.setGeometry(140, 65, 420, 32)
        self.txt_input.returnPressed.connect(self.compute_hashes)

        self.btn_hash = QPushButton("Hash", central)
        self.btn_hash.setGeometry(575, 65, 100, 32)
        self.btn_hash.clicked.connect(self.compute_hashes)

        QLabel("MD5 (Custom):", central).setGeometry(25, 120, 110, 25)
        self.txt_md5_custom = QLineEdit(central)
        self.txt_md5_custom.setGeometry(140, 120, 535, 30)
        self.txt_md5_custom.setReadOnly(True)

        QLabel("MD5 (Library):", central).setGeometry(25, 165, 110, 25)
        self.txt_md5_lib = QLineEdit(central)
        self.txt_md5_lib.setGeometry(140, 165, 535, 30)
        self.txt_md5_lib.setReadOnly(True)

        QLabel("SHA-256:", central).setGeometry(25, 210, 110, 25)
        self.txt_sha256 = QLineEdit(central)
        self.txt_sha256.setGeometry(140, 210, 535, 30)
        self.txt_sha256.setReadOnly(True)

        QLabel("SHA-3 (256):", central).setGeometry(25, 255, 110, 25)
        self.txt_sha3 = QLineEdit(central)
        self.txt_sha3.setGeometry(140, 255, 535, 30)
        self.txt_sha3.setReadOnly(True)

        QLabel("BLAKE2 (512):", central).setGeometry(25, 300, 110, 25)
        self.txt_blake2 = QTextEdit(central)
        self.txt_blake2.setGeometry(140, 300, 535, 90)
        self.txt_blake2.setReadOnly(True)

    def compute_hashes(self):
        text = self.txt_input.text()
        data = text.encode('utf-8')

        self.txt_md5_custom.setText(custom_md5(data))
        self.txt_md5_lib.setText(hashlib.md5(data).hexdigest())
        self.txt_sha256.setText(hashlib.sha256(data).hexdigest())

        sha3_hash = SHA3_256.new()
        sha3_hash.update(data)
        self.txt_sha3.setText(sha3_hash.hexdigest())

        self.txt_blake2.setText(hashlib.blake2b(data, digest_size=64).hexdigest())


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HashUI()
    window.show()
    sys.exit(app.exec_())
