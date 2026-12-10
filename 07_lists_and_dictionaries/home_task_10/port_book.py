
# port_book.py
# This program checks port numbers and identifies their services.

SERVICES = { 22: "ssh",25: "smtp",53: "dns",80: "http",443: "https" }



def describe(port):
    """Return the service name or unknown."""
    return SERVICES.get(port, "unknown")


# Main program
known_ports = []
unknown_ports = []

while True:
    user_input = input("Port (or done): ")

    if user_input == "done":
        break

    if not user_input.isdigit():
        print("Not a number.")
        continue

    port = int(user_input)
    service = describe(port)

    print(f"{port}: {service}")

    if service == "unknown":
        unknown_ports.append(port)
    else:
        known_ports.append(port)

print(f"Known: {len(known_ports)}, Unknown: {len(unknown_ports)}")
print("Unknown ports:", sorted(unknown_ports))
