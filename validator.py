import ipaddress
# Modul validasi input IPv4 dan port
def input_dan_validasi_ip():
    """Meminta input alamat IPv4 dan memvalidasi formatnya."""
    while True:
        target_ip = input("Masukkan alamat IPv4 target (contoh: 127.0.0.1): ").strip()
        try:
            # Validasi format IPv4
            ip_obj = ipaddress.IPv4Address(target_ip)
            return str(ip_obj)
        except ipaddress.AddressValueError:
            print("[ERROR] Format IPv4 tidak valid! Contoh yang benar: 127.0.0.1\n")

def konfigurasi_scan():
    """Menyiapkan target IP dan pengaturan default untuk scanner."""
    target = input_dan_validasi_ip()
    
    config = {
        "target": target,
        "ports": [21, 22, 80, 443, 8080],
        "timeout": 1.0
    }
    return config

if __name__ == "__main__":
    hasil = konfigurasi_scan()
    print("\n--- Konfigurasi Siap ---")
    print(f"Target  : {hasil['target']}")
    print(f"Ports   : {hasil['ports']}")
    print(f"Timeout : {hasil['timeout']} detik")
