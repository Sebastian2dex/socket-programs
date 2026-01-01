from socket import AF_INET, SOCK_STREAM, socket 

HOST = "localhost"
PORT = 8080

server = socket(AF_INET, SOCK_STREAM)

server.bind((HOST, PORT))
server.listen(2)

print(f"server listening on port {PORT}")

conn, addr = server.accept()
print(f"Connection from: {addr}")

with open("received_file.txt", "a") as f:
    while True:
        data = conn.recv(4096)
        if not data:
            break
        f.write(data.decode())

print("File received!")
conn.close()
server.close()