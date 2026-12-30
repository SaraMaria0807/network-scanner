import argparse
from scanner import discover_hosts, scan_ports, grab_banner, COMMON_PORTS

def run(network_cidr):
    print(f"Discovering live hosts on {network_cidr} ...")
    hosts = discover_hosts(network_cidr)
    print(f"Found {len(hosts)} live host(s).\n")

    for ip in hosts:
        print(f"--- {ip} ---")
        open_ports = scan_ports(ip)
        if not open_ports:
            print("  No common ports open (or host blocks these checks).")
            continue
        for port in open_ports:
            service = COMMON_PORTS.get(port, "Unknown")
            banner = grab_banner(ip, port)
            line = f"  Port {port} ({service}): OPEN"
            if banner:
                line += f" - {banner[:60]}"
            print(line)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple local network scanner (for your own network only).")
    parser.add_argument("network", help="CIDR range to scan, e.g. 192.168.1.0/24")
    args = parser.parse_args()
    run(args.network)