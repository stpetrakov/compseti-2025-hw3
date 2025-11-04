
from __future__ import annotations
from typing import Set, Tuple
from .common import Endpoint, make_udp_socket, ENCODING, now_ts

class UdpChatServer:
    def __init__(self, host: str = "0.0.0.0", port: int = 5001) -> None:
        self.ep = Endpoint(host, port)
        self.sock = make_udp_socket(self.ep)
        self.clients: Set[Tuple[str, int]] = set()

    def run(self) -> None:
        print(f"UDP server listening on {self.ep.host}:{self.ep.port}")
        while True:
            data, addr = self.sock.recvfrom(8192)
            self.clients.add(addr)
            text = data.decode(ENCODING, errors="ignore")
            payload = f"[{now_ts()}] {addr}: {text}".encode(ENCODING)
            for c in list(self.clients):
                try:
                    self.sock.sendto(payload, c)
                except Exception:
                    self.clients.discard(c)
