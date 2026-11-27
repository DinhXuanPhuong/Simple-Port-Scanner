#!/usr/bin/env python3
"""Quét cổng TCP đơn giản cho mục đích học tập.
Chỉ quét máy của chính mình hoặc hệ thống bạn được cho phép bằng văn bản."""
import argparse, ipaddress, socket
from concurrent.futures import ThreadPoolExecutor

def parse_ports(spec):
    ports = set()
    for part in spec.split(","):
        if "-" in part:
            a, b = part.split("-"); ports.update(range(int(a), int(b) + 1))
        else:
            ports.add(int(part))
    return sorted(p for p in ports if 0 < p < 65536)

def check(host, port, timeout):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0

def scan(host, ports, timeout=0.5, threads=100):
    with ThreadPoolExecutor(max_workers=threads) as ex:
        res = list(ex.map(lambda p: check(host, p, timeout), ports))
    return [p for p, ok in zip(ports, res) if ok]

def service(port):
    try: return socket.getservbyport(port, "tcp")
    except OSError: return "không rõ"

def main():
    ap = argparse.ArgumentParser(description="Quét cổng TCP (chỉ dùng khi được phép).")
    ap.add_argument("target", help="địa chỉ IP hoặc tên máy"); ap.add_argument("-p", "--ports", default="1-1024")
    ap.add_argument("--timeout", type=float, default=0.5)
    ap.add_argument("--authorized", action="store_true", help="xác nhận bạn được phép quét máy không thuộc mạng nội bộ")
    a = ap.parse_args()
    ip = socket.gethostbyname(a.target)
    if not (ipaddress.ip_address(ip).is_private or ipaddress.ip_address(ip).is_loopback) and not a.authorized:
        raise SystemExit("Từ chối: đích không thuộc mạng nội bộ. Chỉ thêm --authorized khi có sự cho phép bằng văn bản.")
    ports = parse_ports(a.ports)
    print(f"Quét {ip}, {len(ports)} cổng...")
    open_ports = scan(ip, ports, a.timeout)
    for p in open_ports: print(f"  {p}/tcp mở ({service(p)})")
    print(f"Xong: {len(open_ports)} cổng mở.")

if __name__ == "__main__":
    main()
