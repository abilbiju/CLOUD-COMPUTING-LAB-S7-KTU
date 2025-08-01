'''
NAME : ABIL BIJU
CLASS :S7 DS
EXPERIMENT NAME: TCP MULTI_USER CHAT WITH GUI
EXPERIMENT NO:03
DATE: 04/07/2025
'''

#Server.py
import socket
import threading

clients = []
usernames = {}

# Broadcast function to send messages to all connected clients
def broadcast(message, client_socket):
    for client in clients:
        if client != client_socket:
            try:
                client.send(message)
            except:
                client.close()
                clients.remove(client)

# Handle each client
def handle_client(client_socket):
    # Send prompt to user for username, and ensure it's done on client-side
    username = client_socket.recv(1024).decode()  # Get username directly from client
    usernames[client_socket] = username
    clients.append(client_socket)
    
    print(f"{username} has joined the chat!")
    broadcast(f"{username} has joined the chat!\n".encode(), client_socket)
    
    while True:
        try:
            message = client_socket.recv(1024)
            if not message:
                break
            broadcast(f"{username}: {message.decode()}\n".encode(), client_socket)
        except:
            break
    
    print(f"{username} has left the chat.")
    clients.remove(client_socket)
    del usernames[client_socket]
    broadcast(f"{username} has left the chat.\n".encode(), client_socket)
    client_socket.close()

# Start the server
def start_server(host='0.0.0.0', port=65432):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Set socket options to allow reuse of the address
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(5)
    print(f"Server started on {host}:{port}...")

    while True:
        client_socket, client_address = server.accept()
        print(f"New connection from {client_address}")
        client_thread = threading.Thread(target=handle_client, args=(client_socket,))
        client_thread.start()

if __name__ == "__main__":
    start_server()

