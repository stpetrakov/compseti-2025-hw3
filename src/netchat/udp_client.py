
from __future__ import annotations
import sys, threading
from .common import make_udp_socket, ENCODING

class UdpChatClient:
    def __init__(self, host: str, port: int) -> None:
        self.server = (host, port)
        self.sock = make_udp_socket()

    def _rx_loop(self):
        while True:
            try:
                data, _ = self.sock.recvfrom(8192)
            except Exception:
                break
            sys.stdout.write(data.decode(ENCODING, errors="ignore"))
            sys.stdout.flush()

    def run(self):
        print(f"Connected (UDP) to {self.server[0]}:{self.server[1]}. Type messages, Enter to send.")
        t = threading.Thread(target=self._rx_loop, daemon=True)
        t.start()
        for line in sys.stdin:
            self.sock.sendto(line.encode(ENCODING), self.server)
