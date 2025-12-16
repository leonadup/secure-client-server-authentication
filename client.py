import socket

HOST = '127.0.0.1'
PORT = 65432

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((HOST, PORT))
    message = "Hello server"
    certificate = "VALID_CERT"

    data_to_send = f"{message}|{certificate}"
    client_socket.sendall(data_to_send.encode())

