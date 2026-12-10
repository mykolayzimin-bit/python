# Task1 UDP client

import socket

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
    message = "Hello, UDP server!"
    
    client_socket.sendto(message.encode('utf-8'), (SERVER_HOST, SERVER_PORT))
    print(f"Sent: {message}")

    data, server_address = client_socket.recvfrom(1024)
    print(f"Response from server {server_address}: {data.decode('utf-8')}")