import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

# Function for each client
def client_handler(conn, addr):
    print("Connected:", addr)

    message = conn.recv(1024).decode()
    print("Client:", message)

    reply = input("Enter Reply: ")
    conn.send(reply.encode())

    conn.close()


# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind
server.bind((HOST, PORT))

# Listen
server.listen()

print("===================================")
print("Server Started")
print("Waiting for Clients...")
print("===================================")

while True:
    conn, addr = server.accept()

    # Start a new thread for every client
    threading.Thread(target=client_handler, args=(conn, addr)).start()

    