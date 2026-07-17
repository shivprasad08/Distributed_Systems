import socket

HOST = '127.0.0.1'
PORT = 65432

def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        print(f"[CLIENT] Connected to server at {HOST}:{PORT}")
        while True:
            message = input("You: ")
            client_socket.sendall(message.encode('utf-8'))
            if message.strip().lower() == "exit":
                break
            data = client_socket.recv(1024)
            print(f"Server: {data.decode('utf-8')}")

if __name__ == "__main__":
    start_client()