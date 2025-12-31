import ipaddress
import subprocess
import platform

def ping_host(ip):
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "1", "-w", "500", str(ip)]
    else:
        command = ["ping", "-c", "1", "-W", "1", str(ip)]

    result = subprocess.run(
        command,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    return result.returncode == 0

def scan_network(network):
    try:
        net = ipaddress.ip_network(network, strict=False)
    except ValueError:
        print("Geçersiz network adresi!")
        return

    print(f"\nAğ taranıyor: {network}\n")

    for ip in net.hosts():
        if ping_host(ip):
            print(f"[+] Erişilebilir: {ip}")
        else:
            print(f"[-] Erişilemiyor: {ip}")

if __name__ == "__main__":
    network = input("Taranacak network adresini girin (örn: 192.168.1.0/24): ")
    scan_network(network)
