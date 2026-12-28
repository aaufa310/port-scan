
from scanner import scan_ports

print("================================")
print("       PYTHON PORT SCANNER")
print("================================")

target = input("Masukkan target (default localhost): ").strip()

if not target:
    target = "127.0.0.1"

ports_input = input("Masukkan port (contoh 22,80,443): ")

try:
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

except ValueError as error:
    print("Input tidak valid:", error)
