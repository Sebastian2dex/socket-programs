import threading
from socket import socket, AF_INET, SOCK_STREAM

# Constants (change as per your wish)
HOST = "0.0.0.0"    # ANY (use 127.0.0.1 for localhost only)
PORT = 8080
BUFFER_SIZE = 2048

server = socket(AF_INET, SOCK_STREAM)
server.bind((HOST, PORT))

server.listen(5)
print(f"server listening on port {PORT}")

clients = []
nicknames = []

# This broadcasts the message of a client to all other connected clients
def broadcast(msg):
    for client in clients:
        client.send(msg)


# Handle a single client for dealing with the message sent by them and to broadcast it to all others
def handle_client(client: socket):
    while True:
        try:
            msg = client.recv(BUFFER_SIZE)
            if not msg:
                print("Client Disconnected")
                raise Exception("Client Disconnected")
            
            idx = clients.index(client)
            broadcast(f"{nicknames[idx]}: {msg.decode('utf-8')}".encode('utf-8'))

        except:
            idx = clients.index(client)

            name = nicknames[idx]
            nicknames.pop(idx)
            clients.pop(idx)
            broadcast(f"{name} disconnected from the server\n".encode("utf-8"))
            client.close()
            break

# Making sure that no two names are identical or empty
def accept_nickname(client: socket) -> str:

    while True:
        client.send("Enter nickname: ".encode('utf-8'))
        name = client.recv(1024).decode('utf-8').strip()
        if name in nicknames:
            client.send("Name is already taken. Try something else\n".encode('utf-8'))
            continue
        elif name == '':
            client.send("Name must not be empty\n".encode('utf-8'))
            continue
        else:
            client.send('Name accepted\n'.encode('utf-8'))
            return name


def receiver():
    client_fd, client_addr = server.accept()
    nick = accept_nickname(client_fd)
    clients.append(client_fd)
    nicknames.append(nick)
    print(f"Connection from: {client_addr} with username {nick}")

    client_fd.send("You are connected!\n".encode('utf-8'))
    broadcast(f"{nick} joined the chat\n".encode('utf-8'))

    thread = threading.Thread(target=handle_client, args=(client_fd, ))
    thread.start()

if __name__ == '__main__':
    while True:
        receiver()