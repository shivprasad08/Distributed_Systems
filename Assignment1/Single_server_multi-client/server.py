"""
Distributed Systems - Assignment 1 (Extended)
Single-Server, Multi-Client Communication using Sockets + Threading

server.py
A single server that can handle MULTIPLE clients at the same time.
Each client that connects gets its own dedicated thread, so the server
doesn't block waiting on one client before it can accept the next.
"""

import socket
import threading
from datetime import datetime

HOST = '127.0.0.1'
PORT = 65432

# Keeps track of all currently connected clients: {client_id: conn}
# A lock is used because multiple threads will read/write this dict at once.
clients = {}
clients_lock = threading.Lock()
client_counter = 0
counter_lock = threading.Lock()


def handle_client(conn, addr, client_id):
    """This function runs in its own thread — one per connected client."""
    print(f"[SERVER] Client-{client_id} connected from {addr}")

    with clients_lock:
        clients[client_id] = conn

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                # Client closed the connection abruptly
                print(f"[SERVER] Client-{client_id} disconnected (connection closed).")
                break

            message = data.decode('utf-8')
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[SERVER] [{timestamp}] Client-{client_id}: {message}")

            if message.strip().lower() == "exit":
                print(f"[SERVER] Client-{client_id} requested to disconnect.")
                break

            response = f"Server received your message: '{message}' at {timestamp} (you are Client-{client_id})"
            conn.sendall(response.encode('utf-8'))

    except ConnectionResetError:
        print(f"[SERVER] Client-{client_id} connection was reset.")
    finally:
        with clients_lock:
            clients.pop(client_id, None)
        conn.close()
        print(f"[SERVER] Client-{client_id} connection closed. Active clients: {len(clients)}")


def start_server():
    global client_counter

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)  # backlog of 5 pending connections
        print(f"[SERVER] Listening on {HOST}:{PORT} ... (multi-client mode)")

        while True:
            conn, addr = server_socket.accept()  # blocks only until NEXT client connects

            with counter_lock:
                client_counter += 1
                current_id = client_counter

            # Hand off this client to its own thread immediately,
            # so the main loop can go straight back to accept() for the next client.
            thread = threading.Thread(
                target=handle_client, args=(conn, addr, current_id), daemon=True
            )
            thread.start()
            print(f"[SERVER] Total active clients: {len(clients) + 1}")


if __name__ == "__main__":
    start_server()