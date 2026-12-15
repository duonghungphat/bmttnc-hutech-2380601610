import sys
import os
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "./platforms"

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QTextEdit,
    QLineEdit, QPushButton, QMessageBox
)
from PyQt5.QtGui import QFont
import requests


class TranspositionApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Transposition Cipher")
        self.resize(620, 420)

        central = QWidget(self)
        self.setCentralWidget(central)

        title = QLabel("TRANSPOSITION CIPHER", central)
        title.setGeometry(160, 15, 320, 40)
        title.setFont(QFont("Arial", 16, QFont.Bold))

        QLabel("Plain Text:", central).setGeometry(30, 75, 90, 25)
        self.txt_plain_text = QTextEdit(central)
        self.txt_plain_text.setGeometry(130, 75, 450, 90)

        QLabel("Key:", central).setGeometry(30, 185, 90, 25)
        self.txt_key = QLineEdit(central)
        self.txt_key.setGeometry(130, 185, 450, 32)

        QLabel("Cipher Text:", central).setGeometry(30, 235, 90, 25)
        self.txt_cipher_text = QTextEdit(central)
        self.txt_cipher_text.setGeometry(130, 235, 450, 90)

        self.btn_encrypt = QPushButton("Encrypt", central)
        self.btn_encrypt.setGeometry(200, 350, 100, 32)
        self.btn_encrypt.clicked.connect(self.call_api_encrypt)

        self.btn_decrypt = QPushButton("Decrypt", central)
        self.btn_decrypt.setGeometry(380, 350, 100, 32)
        self.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/transposition/encrypt"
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
        url = "http://127.0.0.1:5000/api/transposition/decrypt"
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
    window = TranspositionApp()
    window.show()
    sys.exit(app.exec_())
