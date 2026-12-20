import socket

HOST = "127.0.0.1"
PORT = 6000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client_socket.connect((HOST, PORT))

    domain = input("Enter domain name: ").strip()

    client_socket.sendall(domain.encode())

    response = client_socket.recv(4096).decode()

    print("\nDNS Resolution Result:")
    print(response)

except ConnectionRefusedError:
    print("Error: DNS Server is not running.")

except OSError as error:
    print("Network Error:", error)

finally:
    client_socket.close()