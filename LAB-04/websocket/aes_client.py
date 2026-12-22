import asyncio
import json
import tornado.websocket


async def main():
    url = "ws://localhost:8889/websocket/aes/"
    conn = await tornado.websocket.websocket_connect(url)
    print(f"Connected to {url}")
    try:
        while True:
            message = input("Enter message to encrypt ('exit' to quit): ")
            if message == "exit":
                break
            await conn.write_message(message)
            reply = await conn.read_message()
            if reply is None:
                print("Server closed connection.")
                break
            data = json.loads(reply)
            print("AES Key (hex):      ", data["aes_key_hex"])
            print("Encrypted (hex):    ", data["encrypted_hex"])
            print("-" * 50)
    finally:
        conn.close()


if __name__ == "__main__":
    asyncio.run(main())
