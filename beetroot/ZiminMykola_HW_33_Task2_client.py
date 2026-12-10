# Task 2 Client

import socket
import json

HOST = '127.0.0.1'  # The server's hostname or IP address
PORT = 65432        # The port used by the server

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    my_key = int(input('Your key: '))
    my_strValue = input('Your str: ')
    my_data = {"text":my_strValue, "key":my_key}
    s.sendall(json.dumps(my_data).encode())
    data = s.recv(1024)

print('Received', repr(data.decode('utf-8')))