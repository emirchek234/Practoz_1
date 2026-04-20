import socket
import threading

clients = []
lock = threading.Lock()

def broadcast(message, sender_socket=None):
    with lock:
        for client in clients:
            if client != sender_socket:
                try:
                    client.send(message.encode('utf-8'))
                except:
                    pass

def handle_client(client_socket, addr):
    print(f"[+] {addr} подключился")
    # Приветствие
    try:
        client_socket.send("Добро пожаловать в чат!".encode('utf-8'))
    except:
        pass
    # Оповещение всех о новом участнике
    broadcast(f"--- {addr} присоединился к чату ---", sender_socket=client_socket)
    
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break
            msg = data.decode('utf-8')
            print(f"{addr}: {msg}")
            broadcast(f"{addr}: {msg}", sender_socket=client_socket)
        except:
            break
    
    with lock:
        if client_socket in clients:
            clients.remove(client_socket)
    client_socket.close()
    broadcast(f"--- {addr} покинул чат ---")
    print(f"[-] {addr} отключился")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('127.0.0.1', 5001))
server.listen(5)
print("Сервер запущен на 127.0.0.1:5001")

while True:
    client_socket, addr = server.accept()
    with lock:
        clients.append(client_socket)
    thread = threading.Thread(target=handle_client, args=(client_socket, addr))
    thread.daemon = True
    thread.start()