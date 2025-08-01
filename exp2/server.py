'''
NAME : ABIL BIJU
CLASS :S7 DS
EXPERIMENT NAME: UDP SERVER-CLIENT
EXPERIMENT NO:02
DATE: 04/07/2025
'''
#Server.py
import socket

def start_server(host='127.0.0.1', port=65432):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((host, port))
        print(f"Server listening on {host}:{port} for UDP messages")

        while True:  # Continuously receive messages from clients
            data, addr = s.recvfrom(1024)  # Receive data and the sender's address
            if not data:
                print(f"Connection closed by {addr}")
                continue

            message = data.decode().strip()
            print(f"Received from client {addr}: {message}")

            # If client sends exit command, shut down server
            if message in ('exit', 'q'):
                print("Exit command received. Shutting down server.")
                s.sendto("Server shutting down...".encode(), addr)  # Send shutdown message
                break  # Exit the loop and stop the server

            s.sendto(data, addr)  # Echo the message back to the client

if __name__ == "__main__":
    start_server()

