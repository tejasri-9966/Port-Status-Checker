
import socket

# Only these hosts are permitted for scanning
ALLOWED_HOSTS = {"127.0.0.1", "scanme.nmap.org"}

# Maximum number of ports allowed in one scan
MAX_PORTS = 100


def parse_ports(text):
    """Validate and convert a port number or range into a list."""

    text = text.strip()

    try:
        if "-" in text:
            start, end = (int(x.strip()) for x in text.split("-", 1))
        else:
            start = end = int(text)

    except ValueError:
        raise ValueError(
            "Enter a valid port (8000) or range (20-25)."
        )

    if not (1 <= start <= 65535 and 1 <= end <= 65535):
        raise ValueError("Ports must be between 1 and 65535.")

    if start > end:
        raise ValueError(
            "Starting port must not exceed ending port."
        )

    if end - start + 1 > MAX_PORTS:
        raise ValueError("You can check at most 100 ports.")

    return list(range(start, end + 1))


def check_port(host, port, timeout=1.0):
    """Check whether a TCP port is accepting connections."""

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            return result == 0

    except OSError:
        return False


def main():
    """Get user input, validate it, resolve DNS, and scan ports."""

    host = input("Enter target host (127.0.0.1 or scanme.nmap.org): ")
    host = host.strip().lower()

    # Step 1: Get and validate port input
    try:
        ports = parse_ports(input("Enter port or port range: "))

    except ValueError as err:
        print("Invalid port:", err)
        return

    # Step 2: Resolve the hostname before checking allowed hosts
    try:
        resolved_host = socket.gethostbyname(host)

    except socket.gaierror:
        print(f"Error: Cannot resolve host '{host}'.")
        return

    # Step 3: Allow scanning only permitted hosts
    if host not in ALLOWED_HOSTS:
        print("Error: Use only 127.0.0.1 or scanme.nmap.org.")
        return

    # Step 4: Scan the permitted host
    print(f"\nScanning {host}...")
    print("-" * 35)

    for port in ports:
        if check_port(resolved_host, port):
            status = "Open"
        else:
            status = "Closed"

        print(f"{host}:{port} - {status}")

    print("-" * 35)
    print("Scan completed.")


if __name__ == "__main__":
    main()
