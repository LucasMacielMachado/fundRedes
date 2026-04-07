import socket
import time

UDP_IP = "127.0.0.1"
UDP_PORT = 5081
print("b")

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

with open('animacao.txt', 'r') as arquivo:
    conteudo = arquivo.read().split(';')

for row in conteudo:
    sock.sendto(row.encode("utf-8"), (UDP_IP, UDP_PORT))
    time.sleep(0.5)
    clear = b"\033[H\033[J"
    sock.sendto(clear, (UDP_IP, UDP_PORT))