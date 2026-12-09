import socket

# 1. Create socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Connect to server
client.connect(("127.0.0.1", 12345))

print("Connected to server successfully!")

message = "Hello Server!"
client.send(message.encode())

response = client.recv(1024)

print("Server Response:", response.decode())

client.close()