"""
Distributed Systems - Assignment 1 (Extended Further)
Multi-Server, Multi-Client Communication using Sockets + Threading

server.py
A backend server. Multiple instances of this script run simultaneously
on DIFFERENT ports, forming a pool of servers. Each instance can still
handle MULTIPLE clients concurrently (same threading model as before).

Usage:
    python server.py <SERVER_ID> <PORT>
    e.g. python server.py 1 65001
"""

import socket
import sys
import threading
from datetime import datetime

HOST = '127.0.0.1'

clients = {}
clients_lock = threading.Lock()
client_counter = 0
counter_lock = threading.Lock()


def handle_client(conn, addr, client_id, server_id):
    print(f"[SERVER-{server_id}] Client-{client_id} connected from {addr}")

    with clients_lock:
        clients[client_id] = conn

    try:
        while True:
            data = conn.recv(1024)
            if not data:
                print(f"[SERVER-{server_id}] Client-{client_id} disconnected.")
                break

            message = data.decode('utf-8')
            timestamp = datetime.now().strftime("%H:%M:%S")
            print(f"[SERVER-{server_id}] [{timestamp}] Client-{client_id}: {message}")

            if message.strip().lower() == "exit":
                print(f"[SERVER-{server_id}] Client-{client_id} requested to disconnect.")
                break

            response = (f"Server-{server_id} received your message: '{message}' "
                        f"at {timestamp} (you are Client-{client_id})")
            conn.sendall(response.encode('utf-8'))

    except ConnectionResetError:
        print(f"[SERVER-{server_id}] Client-{client_id} connection was reset.")
    finally:
        with clients_lock:
            clients.pop(client_id, None)
        conn.close()
        print(f"[SERVER-{server_id}] Client-{client_id} closed. Active clients here: {len(clients)}")


def start_server(server_id, port):
    global client_counter

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, port))
        server_socket.listen(5)
        print(f"[SERVER-{server_id}] Listening on {HOST}:{port} ...")

        while True:
            conn, addr = server_socket.accept()

            with counter_lock:
                client_counter += 1
                current_id = client_counter

            thread = threading.Thread(
                target=handle_client, args=(conn, addr, current_id, server_id), daemon=True
            )
            thread.start()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python server.py <SERVER_ID> <PORT>")
        sys.exit(1)

    server_id = sys.argv[1]
    port = int(sys.argv[2])
    start_server(server_id, port)