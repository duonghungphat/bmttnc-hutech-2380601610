import sys
import os
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "./platforms"

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QTextEdit,
    QLineEdit, QPushButton, QMessageBox
)
from PyQt5.QtGui import QFont
import requests


class PlayfairApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Playfair Cipher")
        self.resize(650, 520)

        central = QWidget(self)
        self.setCentralWidget(central)

        title = QLabel("PLAYFAIR CIPHER", central)
        title.setGeometry(205, 15, 260, 40)
        title.setFont(QFont("Arial", 16, QFont.Bold))

        QLabel("Key:", central).setGeometry(30, 70, 90, 25)
        self.txt_key = QLineEdit(central)
        self.txt_key.setGeometry(130, 70, 340, 32)

        self.btn_matrix = QPushButton("Create Matrix", central)
        self.btn_matrix.setGeometry(485, 70, 125, 32)
        self.btn_matrix.clicked.connect(self.call_api_matrix)

        QLabel("Matrix 5x5:", central).setGeometry(30, 115, 90, 25)
        self.txt_matrix = QTextEdit(central)
        self.txt_matrix.setGeometry(130, 115, 480, 95)
        self.txt_matrix.setReadOnly(True)

        QLabel("Plain Text:", central).setGeometry(30, 225, 90, 25)
        self.txt_plain_text = QTextEdit(central)
        self.txt_plain_text.setGeometry(130, 225, 480, 90)

        QLabel("Cipher Text:", central).setGeometry(30, 330, 90, 25)
        self.txt_cipher_text = QTextEdit(central)
        self.txt_cipher_text.setGeometry(130, 330, 480, 90)

        self.btn_encrypt = QPushButton("Encrypt", central)
        self.btn_encrypt.setGeometry(210, 445, 100, 32)
        self.btn_encrypt.clicked.connect(self.call_api_encrypt)

        self.btn_decrypt = QPushButton("Decrypt", central)
        self.btn_decrypt.setGeometry(390, 445, 100, 32)
        self.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_matrix(self):
        url = "http://127.0.0.1:5000/api/playfair/creatematrix"
        payload = {"key": self.txt_key.text()}
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                matrix = response.json()["playfair_matrix"]
                formatted = "\n".join("   ".join(row) for row in matrix)
                self.txt_matrix.setText(formatted)
            else:
                QMessageBox.warning(self, "Error", "Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/playfair/encrypt"
        payload = {
            "plain_text": self.txt_plain_text.toPlainText(),
            "key": self.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.txt_cipher_text.setText(data["encrypted_text"])
                QMessageBox.information(self, "Success", "Encrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", "Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/playfair/decrypt"
        payload = {
            "cipher_text": self.txt_cipher_text.toPlainText(),
            "key": self.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.txt_plain_text.setText(data["decrypted_text"])
                QMessageBox.information(self, "Success", "Decrypted Successfully")
            else:
                QMessageBox.warning(self, "Error", "Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PlayfairApp()
    window.show()
    sys.exit(app.exec_())
