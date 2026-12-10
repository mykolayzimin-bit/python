# Task 1 UDP server

import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
    server_socket.bind((HOST, PORT))
    print(f"UDP server is running on {HOST}:{PORT} and waiting for messages...")

    while True:
        data, client_address = server_socket.recvfrom(1024)
        message = data.decode('utf-8')
        print(f"Received from {client_address}: {message}")

        response = f"Server received your message: '{message}'"
        server_socket.sendto(response.encode('utf-8'), client_address)