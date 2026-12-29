import ipaddress
import socket

def get_service_name(port, protocol="tcp"):
    try:
        return socket.getservbyport(port, protocol)
    except OSError:
        return "unknown"

def scan_ports(target, ports, timeout=1):
    ip = ipaddress.ip_address(target)
    if not ip.is_loopback:
        raise ValueError("Latihan hanya diizinkan pada localhost.")
    results = []
    for port in ports:
        service = get_service_name(port)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        try:
            sock.connect((target, port))
            status = "OPEN"
        except (socket.timeout, ConnectionRefusedError, OSError):
            status = "CLOSED / UNREACHABLE"
        finally:
            sock.close()
        results.append({"port": port, "service": service, "status": status})
    return results

def format_scan_table(results):
    header = f"{'PORT':<8} {'SERVICE':<16} {'STATUS'}"
    separator = "-" * 46
    rows = [f"{r['port']:<8} {r['service']:<16} {r['status']}" for r in results]
    return "\n".join([header, separator, *rows])
