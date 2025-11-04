#!/usr/bin/env python3
from __future__ import annotations

import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

import argparse
from netchat.tcp_server import TcpChatServer
from netchat.tcp_client import TcpChatClient
from netchat.udp_server import UdpChatServer
from netchat.udp_client import UdpChatClient

def main():
    ap = argparse.ArgumentParser(prog="netchat", description="Simple TCP/UDP chat (clean implementation)")
    sub = ap.add_subparsers(dest="proto", required=True)

    tcp = sub.add_parser("tcp")
    tcp_sub = tcp.add_subparsers(dest="role", required=True)
    tcp_srv = tcp_sub.add_parser("server")
    tcp_srv.add_argument("--host", default="0.0.0.0")
    tcp_srv.add_argument("--port", type=int, default=5000)

    tcp_cli = tcp_sub.add_parser("client")
    tcp_cli.add_argument("host")
    tcp_cli.add_argument("port", type=int)

    udp = sub.add_parser("udp")
    udp_sub = udp.add_subparsers(dest="role", required=True)
    udp_srv = udp_sub.add_parser("server")
    udp_srv.add_argument("--host", default="0.0.0.0")
    udp_srv.add_argument("--port", type=int, default=5001)

    udp_cli = udp_sub.add_parser("client")
    udp_cli.add_argument("host")
    udp_cli.add_argument("port", type=int)

    ns = ap.parse_args()

    if ns.proto == "tcp" and ns.role == "server":
        TcpChatServer(ns.host, ns.port).run()
    elif ns.proto == "tcp" and ns.role == "client":
        TcpChatClient(ns.host, ns.port).run()
    elif ns.proto == "udp" and ns.role == "server":
        UdpChatServer(ns.host, ns.port).run()
    elif ns.proto == "udp" and ns.role == "client":
        UdpChatClient(ns.host, ns.port).run()
    else:
        ap.error("Unsupported mode")

if __name__ == "__main__":
    main()
