"""
Distributed Systems - Assignment 1
Client-Server Communication using gRPC

grpc_client.py
Connects to the MessengerService running in grpc_server.py,
sends messages typed by the user, and prints the server's response.
Type 'exit' to quit.

Requires: pip install grpcio grpcio-tools
Also requires messaging_pb2.py and messaging_pb2_grpc.py in the same folder.
"""

import grpc

import messaging_pb2
import messaging_pb2_grpc


def run_client():
    SERVER_ADDRESS = "127.0.0.1:50051"

    # A channel represents the connection to the gRPC server
    with grpc.insecure_channel(SERVER_ADDRESS) as channel:
        stub = messaging_pb2_grpc.MessengerServiceStub(channel)
        print(f"[CLIENT] Connected to gRPC server at {SERVER_ADDRESS}")
        print("[CLIENT] Type a message and press Enter (type 'exit' to quit)\n")

        while True:
            message = input("You: ")
            if message.strip().lower() == "exit":
                print("[CLIENT] Closing connection.")
                break

            # This looks like a normal function call, but under the hood
            # gRPC serializes the request, sends it over HTTP/2, and
            # deserializes the response — that's the RPC abstraction.
            request = messaging_pb2.MessageRequest(sender="Client", content=message)
            response = stub.SendMessage(request)

            print(f"Server: {response.reply}")


if __name__ == "__main__":
    run_client()