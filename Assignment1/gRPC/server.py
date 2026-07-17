"""
Distributed Systems - Assignment 1
Client-Server Communication using gRPC

grpc_server.py
Implements the MessengerService defined in messaging.proto.
Run this first, then run grpc_client.py in another terminal.

Requires: pip install grpcio grpcio-tools
Also requires messaging_pb2.py and messaging_pb2_grpc.py in the same folder
(generated from messaging.proto — see instructions at the bottom of this file).
"""

from concurrent import futures
from datetime import datetime

import grpc

import messaging_pb2
import messaging_pb2_grpc


class MessengerServicer(messaging_pb2_grpc.MessengerServiceServicer):
    """Implements the actual logic for each RPC method defined in the .proto file."""

    def SendMessage(self, request, context):
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[SERVER] [{timestamp}] Received from {request.sender}: {request.content}")

        reply_text = f"Server received your message: '{request.content}' at {timestamp}"
        return messaging_pb2.MessageResponse(reply=reply_text, timestamp=timestamp)


def start_server():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    messaging_pb2_grpc.add_MessengerServiceServicer_to_server(MessengerServicer(), server)

    HOST_PORT = "127.0.0.1:50051"
    server.add_insecure_port(HOST_PORT)
    server.start()
    print(f"[SERVER] gRPC server listening on {HOST_PORT} ...")
    server.wait_for_termination()


if __name__ == "__main__":
    start_server()

# ------------------------------------------------------------------
# To regenerate messaging_pb2.py / messaging_pb2_grpc.py from the .proto:
#   pip install grpcio grpcio-tools
#   python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. messaging.proto
# ------------------------------------------------------------------