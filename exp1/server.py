'''
NAME : ABIL BIJU
CLASS :S7 DS
EXPERIMENT NAME: TCP SERVER-CLIENT
EXPERIMENT NO: 01
DATE: 04/07/2025
'''
#Server.py
import socket

def start_server(host='127.0.0.1', port=65432):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((host, port))
        s.listen()
        print(f"Server listening on {host}:{port}")

        while True:  # Continuously accept new clients
            conn, addr = s.accept()
            with conn:
                print(f"Connected by {addr}")
                while True:
                    data = conn.recv(1024)
                    if not data:
                        print(f"Connection closed by {addr}")
                        break

                    message = data.decode().strip()
                    print(f"Received from client {addr}: {message}")

                    # If client sends exit command, shut down server
                    if message in ('exit', 'q'):
                        print("Exit command received. Shutting down server.")
                        conn.sendall("Server shutting down...".encode())
                        return  # Exit the start_server function and stop the server

                    conn.sendall(data)

if __name__ == "__main__":
    start_server()

