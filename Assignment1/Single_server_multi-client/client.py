"""
Distributed Systems - Assignment 1 (Extended)
Single-Server, Multi-Client Communication using Sockets + Threading

client.py
No changes needed from a single-client design — each time you run this
script in a new terminal, it becomes a NEW, independent client connecting
to the same server. The server tells you which Client-ID you were assigned.
Type 'exit' to disconnect.
"""

import socket

HOST = '127.0.0.1'
PORT = 65432


def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        print(f"[CLIENT] Connected to server at {HOST}:{PORT}")
        print("[CLIENT] Type a message and press Enter (type 'exit' to quit)\n")

        while True:
            message = input("You: ")
            client_socket.sendall(message.encode('utf-8'))

            if message.strip().lower() == "exit":
                print("[CLIENT] Closing connection.")
                break

            data = client_socket.recv(1024)
            if not data:
                print("[CLIENT] Server closed the connection.")
                break
            print(f"Server: {data.decode('utf-8')}")


if __name__ == "__main__":
    start_client()