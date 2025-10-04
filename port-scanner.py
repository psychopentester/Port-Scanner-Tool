import socket
import sys
from datetime import datetime
import pyfiglet
from concurrent.futures import ThreadPoolExecutor

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target, port))
        s.close()
        return port if result == 0 else None
    except:
        return None

def main():
    if len(sys.argv) != 2:
        print("Usage: python port_scanner.py <target>")
        sys.exit()
    
    try:
        target = socket.gethostbyname(sys.argv[1])
    except socket.gaierror:
        print("Hostname could not be resolved")
        sys.exit()
    
    banner = pyfiglet.figlet_format("PORT SCANNER")
    print(banner)
    print("-" * 50)
    print(f"Scanning Target: {target}")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)
    
    try:
        with ThreadPoolExecutor(max_workers=100) as executor:
            results = executor.map(lambda p: scan_port(target, p), range(1, 1025))
            
            for result in results:
                if result:
                    print(f"Port {result} is open")
        
        print("-" * 50)
        print("Scan completed")
        
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit()

if __name__ == "__main__":
    main()