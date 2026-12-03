import socket


def check_port(host: str, port: int, timeout: float = 1.5) -> bool:
    """Checks if a specific TCP port is open on the target host."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            return result == 0
    except socket.gaierror:
        print(f"Error: Unable to resolve hostname '{host}'.")
        return False
    except socket.error as err:
        print(f"Socket error occurred: {err}")
        return False


def main():
    print("=== Port Status Checker ===")
    target = input("Enter target IP or hostname (press Enter for 127.0.0.1): ").strip()
    if not target:
        target = "127.0.0.1"

    port_input = input("Enter port number to check (1-65535): ").strip()

    if not port_input.isdigit():
        print("Error: Please enter a valid numeric port number.")
        return

    port = int(port_input)
    if not (1 <= port <= 65535):
        print("Error: Port number must be between 1 and 65535.")
        return

    print(f"\nScanning {target} on port {port}...")
    is_open = check_port(target, port)

    if is_open:
        print(f"[OPEN]   Port {port} on {target} is OPEN.")
    else:
        print(f"[CLOSED] Port {port} on {target} is CLOSED or filtered.")


if __name__ == "__main__":
    main()
