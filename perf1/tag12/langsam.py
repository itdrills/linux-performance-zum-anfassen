import socket, time

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("0.0.0.0", 9000))
s.listen(8)                                   # Warteschlange für neue Verbindungen: 8
while True:
    verbindung, _ = s.accept()
    time.sleep(0.02)                          # 20 ms "Arbeit" pro Anfrage, eine nach der anderen
    verbindung.sendall(b"HTTP/1.0 200 OK\r\nContent-Length: 2\r\n\r\nok")
    verbindung.close()
