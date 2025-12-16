import socket
import re

HOST = '127.0.0.1'  # localhost
PORT = 65432        # port non utilisé

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket: 
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print("Server is listening...")

    client_connection, addr = server_socket.accept()
    with client_connection:
        received_data = client_connection.recv(1024).decode()
        message, certificate = received_data.split("|")
        if message != "": #check if message is not empty
            if re.search("^[CERT.*]", certificate) is not None: #simple regex to validate certificate
                print("Valid certificate received")
                client_connection.sendall(b"Authentication successful")
            else:
                print("Invalid certificate")
                client_connection.sendall(b"Authentication failed")
        else:
            print('No message received')
            client_connection.sendall(b"No message received")

# Give response for client based on certificate validity