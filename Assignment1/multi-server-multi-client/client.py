"""
Distributed Systems - Assignment 1 (Extended Further)
Multi-Server, Multi-Client Communication using Sockets + Threading

client.py
Step 1: Connect to the Load Balancer and receive a redirect.
Step 2: Connect to the assigned backend server and chat normally,
        exactly like the single-server multi-client version.
Type 'exit' to disconnect.
"""

import socket

LB_HOST = '127.0.0.1'
LB_PORT = 60000


def get_assigned_server():
    """Talks to the load balancer once, to find out which backend server to use."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as lb_socket:
        lb_socket.connect((LB_HOST, LB_PORT))
        data = lb_socket.recv(1024).decode('utf-8')  # e.g. "REDIRECT 127.0.0.1 65002"

    parts = data.split()
    if parts[0] != "REDIRECT":
        raise RuntimeError(f"Unexpected response from load balancer: {data}")

    assigned_host, assigned_port = parts[1], int(parts[2])
    return assigned_host, assigned_port


def start_client():
    print(f"[CLIENT] Contacting load balancer at {LB_HOST}:{LB_PORT} ...")
    server_host, server_port = get_assigned_server()
    print(f"[CLIENT] Load balancer assigned server: {server_host}:{server_port}")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((server_host, server_port))
        print(f"[CLIENT] Connected to {server_host}:{server_port}")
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