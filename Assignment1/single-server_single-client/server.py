import socket
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        print(f"[SERVER] Listening on {HOST}:{PORT} ...")

        while True:
            conn, addr = server_socket.accept()
            with conn:
                print(f"[SERVER] Connected by client {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        break
                    message = data.decode('utf-8')
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    print(f"[SERVER] Received: {message}")
                    if message.strip().lower() == "exit":
                        break
                    response = f"Server received your message: '{message}' at {timestamp}"
                    conn.sendall(response.encode('utf-8'))

if __name__ == "__main__":
    start_server()