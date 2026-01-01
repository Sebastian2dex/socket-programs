import threading
from socket import socket, AF_INET, SOCK_STREAM
import sys

# Constants (should match server settings)
HOST = "127.0.0.1"  # Change to server's IP if running on different machine
PORT = 8080
BUFFER_SIZE = 2048

client = socket(AF_INET, SOCK_STREAM)
running = True

# Continuously receive and display messages from the server
def receive_messages():

    global running

    while running:
        try:
            msg = client.recv(BUFFER_SIZE)
            if not msg:
                print("\n[Connection closed by server]")
                running = False
                break

            decoded_msg = msg.decode('utf-8')


            # Print with newline if the message doesn't already end with one
            if decoded_msg.endswith('\n'):
                print(decoded_msg, end='', flush=True)
            else:
                print(decoded_msg, flush=True)
                
        except Exception as e:
            if running:
                print(f"\n[Connection error: {e}]")
            running = False
            break

# Send messages to the server
def send_messages():

    global running

    while running:
        try:
            msg = input()
            if not running:
                break
            client.send(msg.encode('utf-8'))
        except EOFError:
            running = False
            break
        except Exception as e:
            if running:
                print(f"\n[Error sending: {e}]")
            running = False
            break

def main():

    global running

    try:
        # Connect to server
        print(f"Connecting to {HOST}:{PORT}...")
        client.connect((HOST, PORT))
        print("Connected!\n")
        
        # Start receiving thread
        receive_thread = threading.Thread(target=receive_messages)
        receive_thread.daemon = True
        receive_thread.start()
        
        # Start sending thread
        send_thread = threading.Thread(target=send_messages)
        send_thread.daemon = True
        send_thread.start()
        
        # Wait for threads to finish
        while running:
            receive_thread.join(timeout=0.1)
            if not receive_thread.is_alive():
                break
        
    except ConnectionRefusedError:
        print(f"[Error] Could not connect to server at {HOST}:{PORT}")
        print("Make sure the server is running!")

    except KeyboardInterrupt:
        print("\n[Disconnecting...]")

    except Exception as e:
        print(f"[Error] {e}")

    finally:
        running = False
        try:
            client.close()
        except:
            pass
        print("[Disconnected]")



if __name__ == '__main__':
    main()