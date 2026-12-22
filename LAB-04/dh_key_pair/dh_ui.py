import sys
from cryptography.hazmat.primitives.asymmetric import dh
from cryptography.hazmat.primitives import serialization
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QTextEdit,
    QPushButton, QMessageBox
)
from PyQt5.QtGui import QFont


class DHKeyPairUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Diffie-Hellman Key Pair Exchange")
        self.resize(680, 480)

        central = QWidget(self)
        self.setCentralWidget(central)

        title = QLabel("DIFFIE-HELLMAN KEY EXCHANGE", central)
        title.setGeometry(155, 15, 380, 35)
        title.setFont(QFont("Arial", 15, QFont.Bold))

        self.btn_gen_server = QPushButton("1. Generate Server Public Key", central)
        self.btn_gen_server.setGeometry(30, 65, 250, 32)
        self.btn_gen_server.clicked.connect(self.generate_server_key)

        self.btn_derive = QPushButton("2. Derive Client Shared Secret", central)
        self.btn_derive.setGeometry(390, 65, 260, 32)
        self.btn_derive.clicked.connect(self.derive_client_secret)

        QLabel("Server Public Key (PEM):", central).setGeometry(30, 110, 200, 20)
        self.txt_pub_key = QTextEdit(central)
        self.txt_pub_key.setGeometry(30, 135, 620, 150)
        self.txt_pub_key.setReadOnly(True)

        QLabel("Shared Secret (Hex):", central).setGeometry(30, 300, 200, 20)
        self.txt_shared_secret = QTextEdit(central)
        self.txt_shared_secret.setGeometry(30, 325, 620, 125)
        self.txt_shared_secret.setReadOnly(True)

    def generate_server_key(self):
        try:
            parameters = dh.generate_parameters(generator=2, key_size=2048)
            private_key = parameters.generate_private_key()
            public_key = private_key.public_key()
            pem_bytes = public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            )
            with open("server_public_key.pem", "wb") as f:
                f.write(pem_bytes)
            self.txt_pub_key.setText(pem_bytes.decode("utf-8"))
            QMessageBox.information(self, "Success", "Generated server_public_key.pem successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def derive_client_secret(self):
        try:
            with open("server_public_key.pem", "rb") as f:
                server_public_key = serialization.load_pem_public_key(f.read())
            parameters = server_public_key.parameters()
            client_private_key = parameters.generate_private_key()
            shared_secret = client_private_key.exchange(server_public_key)
            self.txt_shared_secret.setText(shared_secret.hex())
            QMessageBox.information(self, "Success", "Derived Shared Secret successfully!")
        except FileNotFoundError:
            QMessageBox.warning(self, "Missing Key", "Please click '1. Generate Server Public Key' first.")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DHKeyPairUI()
    window.show()
    sys.exit(app.exec_())
