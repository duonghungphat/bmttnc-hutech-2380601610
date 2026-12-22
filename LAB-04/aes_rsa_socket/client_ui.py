import sys
import socket
import threading
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.PublicKey import RSA
from Crypto.Util.Padding import pad, unpad
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QTextEdit,
    QLineEdit, QPushButton, QMessageBox
)
from PyQt5.QtCore import pyqtSignal
from PyQt5.QtGui import QFont


class SocketChatUI(QMainWindow):
    message_received = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setWindowTitle("AES-RSA Socket Chat Client")
        self.resize(620, 460)

        self.client_socket = None
        self.aes_key = None

        central = QWidget(self)
        self.setCentralWidget(central)

        title = QLabel("AES - RSA SOCKET CHAT", central)
        title.setGeometry(175, 10, 300, 35)
        title.setFont(QFont("Arial", 15, QFont.Bold))

        self.btn_connect = QPushButton("Connect to Server", central)
        self.btn_connect.setGeometry(20, 55, 160, 30)
        self.btn_connect.clicked.connect(self.connect_server)

        self.lbl_status = QLabel("Status: Disconnected", central)
        self.lbl_status.setGeometry(200, 60, 380, 20)

        self.txt_chat = QTextEdit(central)
        self.txt_chat.setGeometry(20, 95, 580, 280)
        self.txt_chat.setReadOnly(True)

        self.txt_message = QLineEdit(central)
        self.txt_message.setGeometry(20, 390, 470, 35)
        self.txt_message.setPlaceholderText("Enter message ('exit' to disconnect)...")
        self.txt_message.returnPressed.connect(self.send_message)

        self.btn_send = QPushButton("Send", central)
        self.btn_send.setGeometry(505, 390, 95, 35)
        self.btn_send.clicked.connect(self.send_message)

        self.message_received.connect(self.append_chat)

    def encrypt_message(self, key, message):
        cipher = AES.new(key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(pad(message.encode(), AES.block_size))
        return cipher.iv + ciphertext

    def decrypt_message(self, key, encrypted_message):
        iv = encrypted_message[:AES.block_size]
        ciphertext = encrypted_message[AES.block_size:]
        cipher = AES.new(key, AES.MODE_CBC, iv)
        return unpad(cipher.decrypt(ciphertext), AES.block_size).decode()

    def connect_server(self):
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect(('localhost', 12345))

            client_key = RSA.generate(2048)
            _ = RSA.import_key(self.client_socket.recv(2048))
            self.client_socket.send(client_key.publickey().export_key(format='PEM'))

            encrypted_aes_key = self.client_socket.recv(2048)
            cipher_rsa = PKCS1_OAEP.new(client_key)
            self.aes_key = cipher_rsa.decrypt(encrypted_aes_key)

            self.lbl_status.setText("Status: Connected (AES-RSA Encrypted)")
            self.btn_connect.setEnabled(False)
            self.append_chat("[System] Connected to server securely.")

            t = threading.Thread(target=self.receive_loop, daemon=True)
            t.start()
        except Exception as e:
            QMessageBox.critical(self, "Connection Error", f"Cannot connect to server:\n{e}")

    def receive_loop(self):
        while True:
            try:
                encrypted_message = self.client_socket.recv(1024)
                if not encrypted_message:
                    break
                decrypted = self.decrypt_message(self.aes_key, encrypted_message)
                self.message_received.emit(f"Other: {decrypted}")
            except Exception:
                break
        self.message_received.emit("[System] Disconnected from server.")

    def append_chat(self, text):
        self.txt_chat.append(text)

    def send_message(self):
        if not self.client_socket or not self.aes_key:
            QMessageBox.warning(self, "Not Connected", "Please connect to server first.")
            return
        msg = self.txt_message.text().strip()
        if not msg:
            return
        try:
            encrypted = self.encrypt_message(self.aes_key, msg)
            self.client_socket.send(encrypted)
            self.append_chat(f"Me: {msg}")
            self.txt_message.clear()
            if msg == "exit":
                self.client_socket.close()
                self.client_socket = None
                self.lbl_status.setText("Status: Disconnected")
                self.btn_connect.setEnabled(True)
        except Exception as e:
            QMessageBox.critical(self, "Send Error", str(e))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SocketChatUI()
    window.show()
    sys.exit(app.exec_())
