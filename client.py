import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))
    message = "Hello" #message to send to the server
    certificate = "CERT" #simulated certificate

    data_to_send = f"{message}|{certificate}"
    client_socket.sendall(data_to_send.encode())

