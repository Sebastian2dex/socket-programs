import socket
from socket import AF_INET, SOCK_STREAM

HOST = "localhost"
PORT = 8080

client = socket.socket(AF_INET, SOCK_STREAM)

client.connect((HOST, PORT))

user = input('>> ')
client.sendall(user.encode())

data = client.recv(1024)

print(data.decode("utf-8").strip())

client.close()
