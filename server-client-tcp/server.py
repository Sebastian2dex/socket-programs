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
print(f"Server is listening on \n\t\t{HOST}:{PORT}\n\t\t127.0.0.1:{PORT}")

client_sock, client_addr = server.accept()
print(f"Client Connected from {client_addr}")

client_sock.sendall(b"Hello\n")
print("Data sent to the client")
print("Closing server...")
sleep(2)
print("Server closed")

client_sock.close()
server.close()

