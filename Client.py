import socket
import threading
import sys

def receive_messages(sock):
    """Поток для приёма сообщений от сервера"""
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                print("\nСервер разорвал соединение.")
                break
            print(f"\n{data.decode('utf-8')}")
        except:
            print("\nОшибка соединения. Выход...")
            break
    sys.exit(0)

def send_messages(sock):
    """Основной поток для отправки сообщений"""
    while True:
        msg = input()
        if msg.lower() == 'exit':
            print("Отключение...")
            sock.close()
            sys.exit(0)
        try:
            sock.send(msg.encode('utf-8'))
        except:
            print("Не удалось отправить сообщение.")
            break

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
try:
    client.connect(('127.0.0.1', 5001))
except:
    print("Не удалось подключиться к серверу")
    sys.exit(1)

print("Подключено к чату. Введите 'exit' для выхода.")

thread = threading.Thread(target=receive_messages, args=(client,))
thread.daemon = True
thread.start()

send_messages(client)