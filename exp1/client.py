'''
NAME : ABIL BIJU
CLASS :S7 DS
EXPERIMENT NAME: TCP SERVER-CLIENT
DATE: 04/07/2025
'''
#Client.py
import socket

def start_client(host='127.0.0.1', port=65432):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    	s.connect((host, port))
    	while True:
        	
        	message = input("Enter the message to the server(Type 'exit' or 'q' to exit) ")
        	if message=='exit' or message=='q':
        		print("EXITING....")
        		break
        	print(f"Sending to server: {message}")
        	s.sendall(message.encode())
        
        	data = s.recv(1024)  # Receive response from server
        	print(f"Received from server: {data.decode()}")

if __name__ == "__main__":
    start_client()

