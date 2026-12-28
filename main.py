import ipaddress
from scanner import scan_ports

print("===================================") 
print("        PYTHON PORT SCANNER        ")
print("===================================")

target = input("Masukkan target IPv4 (default 127.0.0.1): ").strip()

if not target:
    target = "127.0.0.1"

try:
    # Validasi format IPv4 (akan memunculkan error jika tidak valid)
    ipaddress.IPv4Address(target)

    ports_input = input("Masukkan port (contoh 22,80,443): ")
    ports = [int(p.strip()) for p in ports_input.split(",")]

    if len(ports) > 20 or any(p < 1 or p > 65535 for p in ports):
        raise ValueError("Port harus 1-65535 dan maksimal 20 port.")

    if len(set(ports)) != len(ports):
        raise ValueError("Port tidak boleh duplikat.")

    results = scan_ports(target, ports)

    print("\nHASIL PEMINDAIAN")
    print("-" * 35)

    for result in results:
        print(f"Port {result['port']}: {result['status']}")

except ipaddress.AddressValueError:
    print("Input tidak valid: Format alamat IPv4 salah (contoh yang benar: 127.0.0.1).")
except ValueError as error:
    print("Input tidak valid:", error)