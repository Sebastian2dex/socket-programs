import socket

TARGET = "google.com"
PORT = 80


client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((TARGET, PORT))
    print("socket sucessfully connected to Google")
except:
    print(f"Error connecting to {TARGET}")

