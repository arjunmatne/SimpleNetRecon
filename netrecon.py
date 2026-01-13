import socket

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((target, port))
        if result == 0:
            print(f"[+] Port {port} is OPEN")
        s.close()
    except Exception as e:
        print(f"Error scanning port {port}: {e}")

def main():
    print("=== SimpleNetRecon ===")
    target = input("Enter target IP: ")
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))

    print(f"\nScanning {target}...\n")

    for port in range(start_port, end_port + 1):
        scan_port(target, port)

    print("\nScan completed.")

if __name__ == "__main__":
    main()
