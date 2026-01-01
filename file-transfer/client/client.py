from socket import AF_INET, SOCK_STREAM, socket 

HOST = "localhost"
PORT = 8080

client = socket(AF_INET, SOCK_STREAM)

client.connect((HOST, PORT))

with open("send_file.txt", "r") as f:
    while True:
        data = f.read(4096)

        if not data:
            break
        client.sendall(data.encode("utf-8"))

client.close()
print("File sent")