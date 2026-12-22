import json
import tornado.ioloop
import tornado.web
import tornado.websocket
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad


class AESWebSocketServer(tornado.websocket.WebSocketHandler):
    def open(self):
        print("Client connected.")

    def on_message(self, message):
        print(f"Received from client: {message}")
        key = get_random_bytes(16)
        cipher = AES.new(key, AES.MODE_CBC)
        ciphertext = cipher.encrypt(pad(message.encode('utf-8'), AES.block_size))
        response = {
            "plain_text": message,
            "aes_key_hex": key.hex(),
            "iv_hex": cipher.iv.hex(),
            "encrypted_hex": (cipher.iv + ciphertext).hex()
        }
        self.write_message(json.dumps(response))

    def on_close(self):
        print("Client disconnected.")


def main():
    app = tornado.web.Application(
        [(r"/websocket/aes/", AESWebSocketServer)],
        websocket_ping_interval=10,
        websocket_ping_timeout=30,
    )
    app.listen(8889)
    print("AES WebSocket Server listening on ws://localhost:8889/websocket/aes/")
    tornado.ioloop.IOLoop.current().start()


if __name__ == "__main__":
    main()
