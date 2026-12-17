import json
import socket
import threading

HOST = "127.0.0.1"
PORT_LAB6 = 56001
PORT_OBJ2 = 56002
PORT_OBJ3 = 56003


def send_msg(port, payload, timeout=0.6):
    try:
        with socket.create_connection((HOST, port), timeout=timeout) as sock:
            sock.sendall((json.dumps(payload) + "\n").encode("utf-8"))
        return True
    except OSError:
        return False


class MessageServer:
    def __init__(self, port, root, on_message):
        self.root = root
        self.on_message = on_message
        self.running = True
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.server.bind((HOST, port))
        self.server.listen(5)
        self.server.settimeout(0.5)
        threading.Thread(target=self._accept_loop, daemon=True).start()

    def _accept_loop(self):
        while self.running:
            try:
                conn, _ = self.server.accept()
            except socket.timeout:
                continue
            except OSError:
                break
            with conn:
                data = conn.recv(4096).decode("utf-8").strip()
                if data:
                    try:
                        msg = json.loads(data)
                        self.root.after(0, self.on_message, msg)
                    except json.JSONDecodeError:
                        pass

    def stop(self):
        self.running = False
        try:
            self.server.close()
        except OSError:
            pass
