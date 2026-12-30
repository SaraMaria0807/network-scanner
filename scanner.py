import socket
import ipaddress
import concurrent.futures

def host_is_alive(ip, timeout=0.5):
    """Try a quick connection to common ports to see if the host responds at all."""
    common_check_ports = [80, 443, 22, 445, 139]
    for port in common_check_ports:
        try:
            with socket.create_connection((str(ip), port), timeout=timeout):
                return True
        except (socket.timeout, ConnectionRefusedError):
            # ConnectionRefusedError still means the HOST is alive, just that port is closed
            return True
        except OSError:
            continue
    return False

def discover_hosts(network_cidr, max_workers=50):
    """network_cidr like '192.168.1.0/24'. Returns list of alive IPs."""
    network = ipaddress.ip_network(network_cidr, strict=False)
    alive = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {executor.submit(host_is_alive, ip): ip for ip in network.hosts()}
        for future in concurrent.futures.as_completed(futures):
            ip = futures[future]
            if future.result():
                alive.append(str(ip))
    return sorted(alive, key=lambda ip: ipaddress.ip_address(ip))

COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS",
    445: "SMB", 3306: "MySQL", 3389: "RDP", 8080: "HTTP-Alt",
}

def scan_ports(ip, ports=None, timeout=0.5):
    ports = ports or COMMON_PORTS.keys()
    open_ports = []
    for port in ports:
        try:
            with socket.create_connection((ip, port), timeout=timeout):
                open_ports.append(port)
        except (socket.timeout, ConnectionRefusedError, OSError):
            continue
    return open_ports

def grab_banner(ip, port, timeout=1.0):
    try:
        with socket.create_connection((ip, port), timeout=timeout) as s:
            s.settimeout(timeout)
            if port in (80, 8080):
                s.sendall(b"HEAD / HTTP/1.0\r\n\r\n")
            banner = s.recv(1024).decode(errors="ignore").strip()
            return banner if banner else None
    except (socket.timeout, OSError):
        return None