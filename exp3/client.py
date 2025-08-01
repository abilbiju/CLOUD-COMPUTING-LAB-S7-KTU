'''
NAME : ABIL BIJU
CLASS :S7 DS
EXPERIMENT NAME: TCP MULTI_USER CHAT WITH GUI
DATE: 04/07/2025
'''
#Client.py

import socket
import threading
import tkinter as tk
from tkinter import simpledialog

# Function to receive messages from the server and update the text_area in the main thread
def receive_messages(client_socket, text_area):
    while True:
        try:
            message = client_socket.recv(1024).decode()
            if message:
                # Safely update the text_area from the main thread
                text_area.after(0, update_text_area, text_area, message)
        except:
            break

# Function to update the text area (this runs in the main thread)
def update_text_area(text_area, message):
    text_area.config(state=tk.NORMAL)  # Allow editing
    # Check if the message is from the user (it will start with "you:")
    if message.startswith("you:"):
        text_area.insert(tk.END, message, "right")  # Right-align the user's message
    else:
        text_area.insert(tk.END, message, "left")  # Left-align other users' messages
    text_area.yview(tk.END)  # Auto-scroll to the bottom
    text_area.config(state=tk.DISABLED)  # Make it read-only again

# Function to send messages to the server
def send_message(client_socket, message_entry, text_area):
    message = message_entry.get()
    if message.lower() == 'exit':
        client_socket.send(f"has left the chat.".encode())
        client_socket.close()
        root.quit()  # Close the Tkinter window
    else:
        # Display the message as "you: <message>" in the chat window (only locally)
        message_to_display = f"you: {message}\n"
        text_area.after(0, update_text_area, text_area, message_to_display)

        # Send the message (without the "you:" prefix) to the server for broadcasting
        client_socket.send(message.encode())
    
    message_entry.delete(0, tk.END)  # Clear the message entry field

# Start the client GUI
def start_client(host='0.0.0.0', port=65432):
    global root, text_area

    # Ask the user for a username (this is handled separately from the chat)
    username = simpledialog.askstring("Username", "Enter your username:")
    
    # If no username is entered, close the app (no further steps)
    if not username:
        print("No username entered, exiting.")
        return

    # Create the main window after username input
    root = tk.Tk()
    root.title("Multi-User Chat")

    # Set up the client socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    # Send the username to the server
    client_socket.send(username.encode())

    # Set up the GUI components
    text_area = tk.Text(root, height=20, width=50, wrap=tk.WORD)
    text_area.pack(padx=10, pady=10)
    text_area.config(state=tk.DISABLED)  # Make the text area read-only

    message_entry = tk.Entry(root, width=40)
    message_entry.pack(padx=10, pady=10)

    send_button = tk.Button(root, text="Send", width=10, command=lambda: send_message(client_socket, message_entry, text_area))
    send_button.pack(pady=5)

    # Define tags for message alignment
    text_area.tag_configure("right", justify=tk.RIGHT)  # Right-aligned text for user messages
    text_area.tag_configure("left", justify=tk.LEFT)    # Left-aligned text for other users' messages

    # Start receiving messages in a separate thread
    receive_thread = threading.Thread(target=receive_messages, args=(client_socket, text_area))
    receive_thread.daemon = True  # This makes the thread exit when the main program ends
    receive_thread.start()

    # Start the Tkinter GUI event loop
    root.mainloop()

if __name__ == "__main__":
    start_client()

