import socket
from datetime import datetime

def scan_ports(target, start_port, end_port):
    print("-" * 50)
    print(f"Scanning target: {target}")
    print(f"Port range: {start_port} - {end_port}")
    print(f"Started at: {datetime.now()}")
    print("-" * 50)

    try:
        target_ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("Hostname could not be resolved. Exiting.")
        return

    open_ports = []

    for port in range(start_port, end_port + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((target_ip, port))
            if result == 0:
                open_ports.append(port)
            sock.close()
        except KeyboardInterrupt:
            print("\nScan interrupted.")
            return
        except socket.error:
            pass

    print("-" * 50)
    print(f"Scan complete. {len(open_ports)} open port(s) found.")
    print(f"Finished at: {datetime.now()}")

if __name__ == "__main__":
    target = input("Enter target IP or hostname: ")
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))
    scan_ports(target, start_port, end_port)
  
