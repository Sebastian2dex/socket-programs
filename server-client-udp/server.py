from socket import socket, AF_INET, SOCK_DGRAM

HOST = "0.0.0.0"
PORT = 8888

server = socket(AF_INET, SOCK_DGRAM)

server.bind((HOST, PORT))
print("Server listening on port 8888")

data, client_addr = server.recvfrom(1024)
print(f"Received: {data.decode()}")

server.sendto(b"Hello\n", client_addr)

server.close()
