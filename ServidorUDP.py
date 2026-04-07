import socket


UDP_IP = "127.0.0.1"
UDP_PORT = 5081
print("a")
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
print("b")

while True:
    data, addr = sock.recvfrom(102400)
    print(f"Received message: {data.decode('utf-8')} from {addr}")