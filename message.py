import socket
import threading

# Function to handle receiving messages from the other PC (as a server)
def handle_incoming_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode('utf-8')
            if message.lower() == 'exit':
                print("Connection closed by the other party.")
                break
            print(f"Other PC: {message}")
        except Exception as e:
            print(f"Error receiving message: {e}")
            break

# Function to handle sending messages to the other PC (as a client)
def send_messages(sock):
    while True:
        message = input("You: ")
        sock.send(message.encode('utf-8'))
        if message.lower() == 'exit':
            print("Disconnected.")
            break

# Function to handle the server-side listening
def start_server(ip, port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((ip, port))
    server.listen(1)
    print(f"Server started on {ip}:{port}")
    
    client_socket, client_address = server.accept()
    print(f"Connected to {client_address}")
    
    # Create a thread to handle receiving messages
    receive_thread = threading.Thread(target=handle_incoming_messages, args=(client_socket,))
    receive_thread.start()
    
    # Handle sending messages
    send_thread = threading.Thread(target=send_messages, args=(client_socket,))
    send_thread.start()

# Function to start the client-side connection
def start_client(ip, port):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((ip, port))
        print(f"Connected to server at {ip}:{port}")
        
        # Create a thread to handle receiving messages
        receive_thread = threading.Thread(target=handle_incoming_messages, args=(client,))
        receive_thread.start()
        
        # Handle sending messages
        send_thread = threading.Thread(target=send_messages, args=(client,))
        send_thread.start()
    
    except Exception as e:
        print(f"Error: {e}")
    finally:
        client.close()

if __name__ == "__main__":
    ip = input("Enter the other PC's IP: ")
    port = int(input("Enter port: "))

    # Ask if this machine will act as a server first
    role = input("Will this machine act as a server? (y/n): ").strip().lower()
    
    if role == 'y':
        start_server(ip, port)
    else:
        start_client(ip, port)
