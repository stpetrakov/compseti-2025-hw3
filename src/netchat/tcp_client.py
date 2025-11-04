
from __future__ import annotations
import sys, threading
from .common import make_tcp_client_socket, ENCODING

class TcpChatClient:
    def __init__(self, host: str, port: int) -> None:
        self.host = host
        self.port = port
        self.sock = make_tcp_client_socket(host, port)
        self.alive = True

    def _rx_loop(self):
        while self.alive:
            try:
                data = self.sock.recv(4096)
            except Exception:
                break
            if not data:
                break
            sys.stdout.write(data.decode(ENCODING, errors="ignore"))
            sys.stdout.flush()
        self.alive = False

    def _tx_loop(self):
        for line in sys.stdin:
            if not self.alive:
                break
            try:
                self.sock.sendall(line.encode(ENCODING))
            except Exception:
                break
        self.alive = False
        try:
            self.sock.shutdown(1)
        except Exception:
            pass

    def run(self):
        print(f"Connected to {self.host}:{self.port}. Type messages and press Enter.")
        t1 = threading.Thread(target=self._rx_loop, daemon=True)
        t2 = threading.Thread(target=self._tx_loop, daemon=True)
        t1.start(); t2.start()
        t1.join(); t2.join()
        self.sock.close()
