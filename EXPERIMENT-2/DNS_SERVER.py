import socket

HOST = "127.0.0.1"
PORT = 6000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind((HOST, PORT))
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    client_socket, address = server_socket.accept()

    print("Client connected:", address)

    try:
        domain = client_socket.recv(1024).decode().strip()
        ip = socket.gethostbyname(domain)
        response = "IP Address: " + ip

    except socket.gaierror:
        response = "Domain name not found."

    client_socket.sendall(response.encode())
    client_socket.close()