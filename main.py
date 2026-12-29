from scanner import scan_ports, format_scan_table
from validator import input_dan_validasi_ip
from report import save_history

print("===============================")
print("      PYTHON PORT SCANNER")
print("===============================")

target = input_dan_validasi_ip()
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
    print(format_scan_table(results))
    save_history(target, results)
    print("Riwayat pemindaian berhasil disimpan ke riwayat.txt")
except ValueError as error:
    print("Input tidak valid:", error)