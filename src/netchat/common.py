
from __future__ import annotations
import socket, sys, time
from dataclasses import dataclass
from typing import Optional

DEFAULT_BUF = 4096
ENCODING = "utf-8"

@dataclass
class Endpoint:
    host: str = "0.0.0.0"
    port: int = 5000

def make_tcp_server_socket(ep: Endpoint, backlog: int = 100) -> socket.socket:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((ep.host, ep.port))
    s.listen(backlog)
    return s

def make_tcp_client_socket(host: str, port: int, timeout: Optional[float] = None) -> socket.socket:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    if timeout is not None:
        s.settimeout(timeout)
    s.connect((host, port))
    return s

def make_udp_socket(bind_ep: Optional[Endpoint] = None) -> socket.socket:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    if bind_ep is not None:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((bind_ep.host, bind_ep.port))
    return s

def safe_recv(sock: socket.socket, n: int = DEFAULT_BUF) -> bytes:
    try:
        return sock.recv(n)
    except (ConnectionResetError, OSError):
        return b""

def now_ts() -> str:
    return time.strftime("%Y-%m-%d %H:%M:%S")

def print_err(*a, **kw):
    print(*a, file=sys.stderr, **kw)
