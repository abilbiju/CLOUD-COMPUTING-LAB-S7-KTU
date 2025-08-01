'''
NAME : ABIL BIJU
CLASS :S7 DS
EXPERIMENT NAME: UDP SERVER-CLIENT
EXPERIMENT NO:02
DATE: 04/07/2025
'''
#Client.py
import socket

def send_message(message, host='127.0.0.1', port=65432):
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.sendto(message.encode(), (host, port))  # Send message to the server
        data, addr = s.recvfrom(1024)  # Receive response from the server
        print(f"Received from server {addr}: {data.decode()}")

if __name__ == "__main__":
    while True:
        msg = input("Enter message to send to server (type 'exit' or 'q' to quit): ")
        if msg in ('exit', 'q'):
            send_message(msg)  # Send the exit command
            break
        else:
            send_message(msg)  # Send normal messages

