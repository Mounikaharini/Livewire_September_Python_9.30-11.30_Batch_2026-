#server

import socket
import os
import struct
HOST = "0.0.0.0"
PORT = 5000
SAVE_FOLDER = "received_files"
os.makedirs(SAVE_FOLDER, exist_ok=True)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)
print("File Transfer Server Started...")
print("Waiting for client connection...")
while True:
    client, address = server.accept()
    print("\nClient connected:", address)
    try:
        # Receive filename length
        name_length = struct.unpack(
            "!I", client.recv(4)
        )[0]
        # Receive filename
        filename = client.recv(name_length).decode()
        # Receive file size
        file_size = struct.unpack(
            "!Q", client.recv(8)
        )[0]
        filename = os.path.basename(filename)
        filepath = os.path.join(SAVE_FOLDER, filename)
        received = 0
        with open(filepath, "wb") as file:
            while received < file_size:
                data = client.recv(
                    min(4096, file_size ,received)
                )
                if not data:
                    raise ConnectionError("File transfer interrupted")
                file.write(data)
                received += len(data)
        print("File received successfully!")
        print("Filename:", filename)
        print("File Size:", file_size, "bytes")
        client.send("File uploaded successfully!".encode())
    except Exception as e:
        print("Transfer failed:", e)
    finally:
        client.close()

#client

import socket
import os
import struct
HOST = "127.0.0.1"
PORT = 5000
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))
print("Connected to File Transfer Server")
file_path = input("Enter file path: ")
if not os.path.isfile(file_path):
    print("File not found!")
    client.close()
    exit()
filename = os.path.basename(file_path)
file_size = os.path.getsize(file_path)

# Send filename length
name_data = filename.encode()
client.sendall(struct.pack("!I", len(name_data)))
# Send filename
client.sendall(name_data)
# Send file size
client.sendall(struct.pack("!Q", file_size))
# Send file content
with open(file_path, "rb") as file:
    while True:
        data = file.read(4096)
        if not data:
            break
        client.sendall(data)
print("File sent successfully!")
response = client.recv(1024).decode()
print("Server Response:", response)
client.close()

