import socket
from time import sleep

HOST = '0.0.0.0'
PORT = 8080

# Create socket
# AF_INET use IPv4 only
# SOCK_STREAM for TCP protocol
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to host and port
server.bind((HOST, PORT))

# Listen
server.listen(1)
print(f"Server is listening on \n{HOST}:{PORT}\n127.0.0.1:{PORT}")

client_sock, client_addr = server.accept()
print(f"Client Connected from {client_addr}")

buffer = client_sock.recv(1024)
print(f"Data received from client: {buffer.decode()}")

client_sock.sendall(b"Hello from server!!\n\n\n")
print("Data sent to the client")
print("Closing server...")
sleep(2)
print("Server closed")

client_sock.close()
server.close()

