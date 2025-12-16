import socket

HOST = '127.0.0.1'  # localhost
PORT = 65432        # port non utilisé

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print("Server is listening...")

    conn, addr = server_socket.accept()
    with conn:
        print(f"Connected by {addr}")
        data = conn.recv(1024)
        if data:
            print("Received:", data.decode())
            conn.sendall(b"Message received by server")
