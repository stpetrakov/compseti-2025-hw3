
from __future__ import annotations
import selectors, socket, types
from .common import Endpoint, make_tcp_server_socket, safe_recv, ENCODING, now_ts

class TcpChatServer:
    def __init__(self, host: str = "0.0.0.0", port: int = 5000) -> None:
        self.ep = Endpoint(host, port)
        self.sel = selectors.DefaultSelector()
        self.server = make_tcp_server_socket(self.ep)

    def _accept(self, sock: socket.socket) -> None:
        conn, addr = sock.accept()
        conn.setblocking(False)
        data = types.SimpleNamespace(addr=addr)
        self.sel.register(conn, selectors.EVENT_READ, data=data)
        self._broadcast(f"[{now_ts()}] joined {addr}\n".encode(ENCODING), exclude=conn)

    def _read(self, key: selectors.SelectorKey) -> None:
        sock = key.fileobj
        data = key.data
        chunk = safe_recv(sock)
        if not chunk:
            self._disconnect(sock, data.addr)
            return
        msg = f"[{now_ts()}] {data.addr}: {chunk.decode(ENCODING, errors='ignore')}"
        self._broadcast(msg.encode(ENCODING), exclude=None)

    def _disconnect(self, sock: socket.socket, addr) -> None:
        try:
            self.sel.unregister(sock)
        except Exception:
            pass
        try:
            sock.close()
        except Exception:
            pass
        self._broadcast(f"[{now_ts()}] left {addr}\n".encode(ENCODING), exclude=None)

    def _broadcast(self, payload: bytes, exclude: socket.socket | None) -> None:
        for key in list(self.sel.get_map().values()):
            if key.fileobj is self.server:
                continue
            if exclude is not None and key.fileobj is exclude:
                continue
            try:
                key.fileobj.send(payload)
            except Exception:
                try:
                    self.sel.unregister(key.fileobj)
                except Exception:
                    pass
                try:
                    key.fileobj.close()
                except Exception:
                    pass

    def run(self) -> None:
        self.server.setblocking(False)
        self.sel.register(self.server, selectors.EVENT_READ, data=None)
        print(f"TCP server listening on {self.ep.host}:{self.ep.port}")
        try:
            while True:
                events = self.sel.select(timeout=1.0)
                for key, mask in events:
                    if key.data is None:
                        self._accept(key.fileobj)
                    else:
                        if mask & selectors.EVENT_READ:
                            self._read(key)
        finally:
            self.sel.close()
            self.server.close()
