
import socket
import ipaddress

def scan_ports(target, ports):
    # Batasi target ke localhost untuk latihan.
    ip = ipaddress.ip_address(target)

    if not ip.is_loopback:
        raise ValueError("Latihan hanya diizinkan pada localhost.")

    results = []

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        try:
            sock.connect((target, port))
            status = "OPEN"
        except (socket.timeout, ConnectionRefusedError, OSError):
            status = "CLOSED / UNREACHABLE"
        finally:
            sock.close()

        results.append({
            "port": port,
            "status": status
        })

    return results
