import socket

HOST = '127.0.0.1'  # localhost
PORT = 65432        # port non utilisé

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print("Server is listening...")

    conn, addr = server_socket.accept()
    with conn:
        data = conn.recv(1024).decode()
        message, certificate = data.split("|")

        if certificate == "VALID_CERT":
            print("Valid certificate received")
            conn.sendall(b"Authentication successful")
        else:
            print("Invalid certificate")
            conn.sendall(b"Authentication failed")
