"""
Distributed Systems - Assignment 1 (Extended Further)
Multi-Server, Multi-Client Communication using Sockets + Threading

load_balancer.py
A single, well-known entry point that clients connect to FIRST.
It picks a backend server using round-robin and tells the client
to redirect there, then closes the LB connection.

Run this AFTER starting your backend servers (ms_server.py instances).
"""

import socket
import threading

HOST = '127.0.0.1'
LB_PORT = 60000

# Pool of backend servers: (host, port) for each running ms_server.py instance
BACKEND_SERVERS = [
    ('127.0.0.1', 65001),
    ('127.0.0.1', 65002),
    ('127.0.0.1', 65003),
]

rr_index = 0
rr_lock = threading.Lock()


def get_next_server():
    """Round-robin selection: cycles through the backend server pool."""
    global rr_index
    with rr_lock:
        server = BACKEND_SERVERS[rr_index % len(BACKEND_SERVERS)]
        rr_index += 1
    return server


def handle_client(conn, addr):
    assigned_host, assigned_port = get_next_server()
    print(f"[LOAD BALANCER] Client {addr} -> redirected to {assigned_host}:{assigned_port}")

    redirect_msg = f"REDIRECT {assigned_host} {assigned_port}"
    conn.sendall(redirect_msg.encode('utf-8'))
    conn.close()


def start_load_balancer():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as lb_socket:
        lb_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        lb_socket.bind((HOST, LB_PORT))
        lb_socket.listen(10)
        print(f"[LOAD BALANCER] Listening on {HOST}:{LB_PORT} ...")
        print(f"[LOAD BALANCER] Backend pool: {BACKEND_SERVERS}\n")

        while True:
            conn, addr = lb_socket.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    start_load_balancer()