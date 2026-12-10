
# File: ip_counter.py
# This program counts IP addresses and finds the most frequent IP.

def count_ips(ips):
    """Count how many times each IP address appears."""
    counts = {}

    for ip in ips:
        if ip in counts:
            counts[ip] += 1
        else:
            counts[ip] = 1

    return counts


def most_frequent(counts):
    """Return a tuple (IP, count) of the most frequent IP."""
    frequent_ip = None
    max_count = 0

    for ip in sorted(counts):
        if counts[ip] > max_count:
            max_count = counts[ip]
            frequent_ip = ip

    return (frequent_ip, max_count)


# Main program
ips = []

print("IP addresses:")

while True:
    line = input()

    if line == "":
        break

    ips.extend(line.split())

if not ips:
    print("No addresses.")
else:
    counts = count_ips(ips)

    print("Total:", len(ips))
    print("Unique:", len(counts))

    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")

    ip, count = most_frequent(counts)

    print(f"Most frequent: {ip} ({count})")
