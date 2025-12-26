import socket
import threading

# Server configuration
HOST = "127.0.0.1"
PORT = 5555

# Create server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
usernames = []

print("✅ Server is running...")

# Broadcast message to all clients
def broadcast(message):
    for client in clients:
        client.send(message)

# Handle individual client
def handle_client(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            if client in clients:
                index = clients.index(client)
                username = usernames[index]

                clients.remove(client)
                usernames.remove(username)
                client.close()

                broadcast(f"❌ {username} left the chat!".encode("utf-8"))
                print(f"❌ {username} disconnected")
            break

# Accept new connections
def receive_connections():
    while True:
        client, address = server.accept()
        print(f"📡 Connected with {address}")

        client.send("USERNAME".encode("utf-8"))
        username = client.recv(1024).decode("utf-8")

        usernames.append(username)
        clients.append(client)

        print(f"👤 Username: {username}")
        broadcast(f"✅ {username} joined the chat!".encode("utf-8"))

        client.send("Connected to the server!".encode("utf-8"))

        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

receive_connections()
