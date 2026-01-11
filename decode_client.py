import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("localhost", 5001))

with open("", "r") as f:
   text = f.read()
   msg = text.encode()
client_socket.send(msg)
data = client_socket.recv(1024).decode()
print("server:", data)
msg = input("Type of encryption: ").strip().lower().encode()
client_socket.send(msg)
data = client_socket.recv(4096).decode()
print("server sent: decode =\n" + data)
client_socket.close()

