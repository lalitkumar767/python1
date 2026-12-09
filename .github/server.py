import socket

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind IP and port
server.bind(("127.0.0.1", 12345))

# Listen for client
server.listen(1)

print("Server is waiting for client...")

client, address = server.accept()

print("Connected with:", address)

message = client.recv(1024)

print("Client Message:", message.decode())

response = "Hello Client! Message received."
client.send(response.encode())

client.close()
server.close()