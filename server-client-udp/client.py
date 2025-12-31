from socket import socket, AF_INET, SOCK_DGRAM

HOST = "localhost"
PORT = 8888

client = socket(AF_INET, SOCK_DGRAM)

client.sendto(b"Hello Server!", (HOST, PORT))

data, c_addr = client.recvfrom(1024)

print(data.decode())

client.close()
