
<<<<<<< HEAD
import ipaddress
import socket


def get_service_name(port, protocol="tcp"):
    try:
        return socket.getservbyport(port, protocol)
    except OSError:
        return "unknown"


def scan_ports(target, ports, timeout=1):
=======
import socket
import ipaddress

def scan_ports(target, ports):
>>>>>>> master
    # Batasi target ke localhost untuk latihan.
    ip = ipaddress.ip_address(target)

    if not ip.is_loopback:
        raise ValueError("Latihan hanya diizinkan pada localhost.")

    results = []

    for port in ports:
<<<<<<< HEAD
        service = get_service_name(port)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
=======
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
>>>>>>> master

        try:
            sock.connect((target, port))
            status = "OPEN"
        except (socket.timeout, ConnectionRefusedError, OSError):
            status = "CLOSED / UNREACHABLE"
        finally:
            sock.close()

        results.append({
            "port": port,
<<<<<<< HEAD
            "service": service,
            "status": status,
        })

    return results


def format_scan_table(results):
    header = f"{'PORT':<8} {'SERVICE':<16} {'STATUS'}"
    separator = "-" * 46
    rows = [
        f"{item['port']:<8} {item['service']:<16} {item['status']}"
        for item in results
    ]
    return "\n".join([header, separator, *rows])
=======
            "status": status
        })

    return results
>>>>>>> master
