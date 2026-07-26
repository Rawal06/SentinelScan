import socket
from report import save_report

def scan_port(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((ip, port))

    if result == 0:
        print(f"Port {port} is OPEN")
        save_report(ip, port, "OPEN")
    else:
        print(f"Port {port} is CLOSED")
        save_report(ip, port, "CLOSED")

    s.close()