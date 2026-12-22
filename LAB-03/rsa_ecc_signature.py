import sys
import os
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "./platforms"

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QTextEdit,
    QPushButton, QMessageBox, QGroupBox
)
from PyQt5.QtGui import QFont
import requests


class RSAECCSignatureApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RSA & ECC Digital Signature")
        self.resize(960, 440)

        central = QWidget(self)
        self.setCentralWidget(central)

        title = QLabel("RSA & ECC DIGITAL SIGNATURE", central)
        title.setGeometry(280, 15, 420, 40)
        title.setFont(QFont("Arial", 16, QFont.Bold))

        # --- RSA GROUP ---
        rsa_group = QGroupBox("RSA Signature", central)
        rsa_group.setGeometry(20, 65, 450, 350)

        self.btn_rsa_gen = QPushButton("Generate RSA Keys", rsa_group)
        self.btn_rsa_gen.setGeometry(150, 25, 160, 28)
        self.btn_rsa_gen.clicked.connect(self.rsa_gen_keys)

        QLabel("Information:", rsa_group).setGeometry(15, 70, 85, 20)
        self.txt_rsa_info = QTextEdit(rsa_group)
        self.txt_rsa_info.setGeometry(105, 70, 325, 90)

        QLabel("Signature:", rsa_group).setGeometry(15, 180, 85, 20)
        self.txt_rsa_sign = QTextEdit(rsa_group)
        self.txt_rsa_sign.setGeometry(105, 180, 325, 95)

        self.btn_rsa_sign = QPushButton("RSA Sign", rsa_group)
        self.btn_rsa_sign.setGeometry(135, 295, 100, 32)
        self.btn_rsa_sign.clicked.connect(self.rsa_sign)

        self.btn_rsa_verify = QPushButton("RSA Verify", rsa_group)
        self.btn_rsa_verify.setGeometry(285, 295, 100, 32)
        self.btn_rsa_verify.clicked.connect(self.rsa_verify)

        # --- ECC GROUP ---
        ecc_group = QGroupBox("ECC Signature", central)
        ecc_group.setGeometry(490, 65, 450, 350)

        self.btn_ecc_gen = QPushButton("Generate ECC Keys", ecc_group)
        self.btn_ecc_gen.setGeometry(150, 25, 160, 28)
        self.btn_ecc_gen.clicked.connect(self.ecc_gen_keys)

        QLabel("Information:", ecc_group).setGeometry(15, 70, 85, 20)
        self.txt_ecc_info = QTextEdit(ecc_group)
        self.txt_ecc_info.setGeometry(105, 70, 325, 90)

        QLabel("Signature:", ecc_group).setGeometry(15, 180, 85, 20)
        self.txt_ecc_sign = QTextEdit(ecc_group)
        self.txt_ecc_sign.setGeometry(105, 180, 325, 95)

        self.btn_ecc_sign = QPushButton("ECC Sign", ecc_group)
        self.btn_ecc_sign.setGeometry(135, 295, 100, 32)
        self.btn_ecc_sign.clicked.connect(self.ecc_sign)

        self.btn_ecc_verify = QPushButton("ECC Verify", ecc_group)
        self.btn_ecc_verify.setGeometry(285, 295, 100, 32)
        self.btn_ecc_verify.clicked.connect(self.ecc_verify)

    def rsa_gen_keys(self):
        try:
            r = requests.get("http://127.0.0.1:5000/api/rsa/generate_keys")
            if r.status_code == 200:
                QMessageBox.information(self, "RSA", r.json()["message"])
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def rsa_sign(self):
        try:
            r = requests.post(
                "http://127.0.0.1:5000/api/rsa/sign",
                json={"message": self.txt_rsa_info.toPlainText()}
            )
            if r.status_code == 200:
                self.txt_rsa_sign.setText(r.json()["signature"])
                QMessageBox.information(self, "RSA", "Signed Successfully")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def rsa_verify(self):
        try:
            r = requests.post(
                "http://127.0.0.1:5000/api/rsa/verify",
                json={
                    "message": self.txt_rsa_info.toPlainText(),
                    "signature": self.txt_rsa_sign.toPlainText()
                }
            )
            if r.status_code == 200:
                text = "Verified Successfully" if r.json()["is_verified"] else "Verified Fail"
                QMessageBox.information(self, "RSA", text)
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def ecc_gen_keys(self):
        try:
            r = requests.get("http://127.0.0.1:5000/api/ecc/generate_keys")
            if r.status_code == 200:
                QMessageBox.information(self, "ECC", r.json()["message"])
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def ecc_sign(self):
        try:
            r = requests.post(
                "http://127.0.0.1:5000/api/ecc/sign",
                json={"message": self.txt_ecc_info.toPlainText()}
            )
            if r.status_code == 200:
                self.txt_ecc_sign.setText(r.json()["signature"])
                QMessageBox.information(self, "ECC", "Signed Successfully")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def ecc_verify(self):
        try:
            r = requests.post(
                "http://127.0.0.1:5000/api/ecc/verify",
                json={
                    "message": self.txt_ecc_info.toPlainText(),
                    "signature": self.txt_ecc_sign.toPlainText()
                }
            )
            if r.status_code == 200:
                text = "Verified Successfully" if r.json()["is_verified"] else "Verified Fail"
                QMessageBox.information(self, "ECC", text)
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RSAECCSignatureApp()
    window.show()
    sys.exit(app.exec_())
