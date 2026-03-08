import socket

def scan_port(host, port):
    s = socket.socket()
    s.settimeout(0.5)

    try:
        s.connect((host, port))
        print(f"[+] Port open: {port}")
    except:
        pass


def scan_host(host):
    print(f"Scanning {host}")

    for port in range(1, 1025):
        scan_port(host, port)
