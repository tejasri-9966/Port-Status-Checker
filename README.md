# Port Status Checker

## Project Overview
The Port Status Checker is a Python-based cybersecurity tool that checks whether specified TCP ports are open or closed on an authorized target system.

It uses Python's socket programming to establish TCP connections and identify port status.

## Features
- Checks individual TCP ports.
- Scans a range of ports.
- Validates port numbers and ranges.
- Supports a maximum of 100 ports per scan.
- Uses a connection timeout of 1 second.
- Handles DNS resolution errors.
- Restricts scanning to permitted hosts.
- Displays whether each port is Open or Closed.

## Technologies Used
- Python 3
- Socket Programming
- Visual Studio Code

## Project Files
- `port_checker.py` – Main port scanning program.
- `README.md` – Project documentation.
- `permission_and_ethics.md` – Permission and ethical guidelines.
- `port_reference.md` – Common port reference.
- `test_plan.md` – Testing instructions.

## How to Run

### 1. Open the project folder
Open the project folder in Visual Studio Code.

### 2. Run the program

```bash
python port_checker.py
```

### 3. Enter the target host

Permitted targets:
- `127.0.0.1` – Your own computer.
- `scanme.nmap.org` – Permitted practice target under its usage guidelines.

### 4. Enter a port or port range

Examples:

```text
8000
```

or

```text
7995-8005
```

## Sample Output

### Test 1: Open Port

When a local server is running on port 8000:

```text
Scanning 127.0.0.1...
127.0.0.1:8000 - Open
Scan completed.
```

### Test 2: Closed Port

When no service is running on port 8000:

```text
Scanning 127.0.0.1...
127.0.0.1:8000 - Closed
Scan completed.
```

### Test 3: Port Range Scanning

When the local server is running on port 8000:

```text
Scanning 127.0.0.1...
127.0.0.1:7995 - Closed
127.0.0.1:7996 - Closed
127.0.0.1:7997 - Closed
127.0.0.1:7998 - Closed
127.0.0.1:7999 - Closed
127.0.0.1:8000 - Open
127.0.0.1:8001 - Closed
127.0.0.1:8002 - Closed
127.0.0.1:8003 - Closed
127.0.0.1:8004 - Closed
127.0.0.1:8005 - Closed
Scan completed.
```

### Test 4: Invalid Port Input

The program rejects invalid port numbers, non-numeric input, ranges exceeding 100 ports, and ranges where the starting port is greater than the ending port.

### Test 5: DNS Resolution Error

For an unresolvable hostname, the program displays an error message instead of crashing.

## Common Port Reference

| Port | Service | Description |
|---|---|---|
| 20, 21 | FTP | File transfer |
| 22 | SSH | Secure remote login |
| 23 | Telnet | Unencrypted remote login |
| 25 | SMTP | Email transfer |
| 53 | DNS | Domain name resolution |
| 80 | HTTP | Web traffic |
| 443 | HTTPS | Secure web traffic |
| 3306 | MySQL | Database service |
| 3389 | RDP | Remote desktop |
| 5432 | PostgreSQL | Database service |
| 8000 | HTTP Development Server | Local development |

## Security and Ethical Considerations

- Scan only systems that you own or have explicit permission to test.
- The program is restricted to `127.0.0.1` and `scanme.nmap.org`.
- Follow the usage guidelines for scanme.nmap.org.
- Do not scan unauthorized systems.
- Unauthorized access and scanning may violate applicable laws, including India's Information Technology Act, 2000.

## Limitations

- The tool checks TCP connections only.
- It does not identify the exact service running on a port.
- It reports unsuccessful connections as Closed and cannot reliably distinguish filtered ports from closed ports.
- It supports IPv4 hostname resolution.
- A maximum of 100 ports can be checked in one scan.

## Conclusion

The Port Status Checker demonstrates basic network security concepts, TCP socket programming, port validation, DNS resolution, and responsible security testing using Python.
