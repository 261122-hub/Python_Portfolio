
# ioc_tracker.py
# Purpose: Tracks Indicators of Compromise (IOCs) in a login log.
# It analyzes failed login attempts, counts failures by IP,
# looks up users, checks blocked IP addresses, and watches IPs.

ALERT_LIMIT = 3

LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]

BLOCKLIST = ("203.0.113.9", "198.51.100.66")

watchlist = set()


def failed_events():
    """Return all FAILED events from the login log."""
    return [event for event in LOG if event[1] == "FAILED"]


def count_by_ip(events):
    """Count how many events belong to each IP address."""
    counts = {}

    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1

    return counts


def users_of(events):
    """Return a set containing the usernames in the events."""
    return {event[2] for event in events}


def group_by_user(events):
    """Group IP addresses according to their usernames."""
    groups = {}

    for event in events:
        user = event[2]
        ip = event[3]

        if user not in groups:
            groups[user] = []

        if ip not in groups[user]:
            groups[user].append(ip)

    for user in groups:
        groups[user].sort()

    return groups


def top_ip(counts):
    """Return the IP with the highest count; sorted order breaks ties."""
    if not counts:
        return ("", 0)

    ordered_ips = sorted(counts)
    best_ip = max(ordered_ips, key=lambda ip: counts[ip])

    return (best_ip, counts[best_ip])


def show_summary():
    """Display the total events, failures, unique IPs, and users."""
    failures = failed_events()

    all_ips = {event[3] for event in LOG}

    failure_users = sorted(users_of(failures))

    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failures)}")
    print(f"Unique IPs: {len(all_ips)}")
    print("Users with failures:", ", ".join(failure_users))


def show_counts():
    """Display failures by IP, alerts, and the top IP."""
    failures = failed_events()
    counts = count_by_ip(failures)

    for ip in sorted(counts):
        message = f"{ip}: {counts[ip]}"

        if counts[ip] >= ALERT_LIMIT:
            message += " ALERT"

        print(message)

    ip, count = top_ip(counts)

    if ip:
        print(f"Top: {ip} ({count})")


def show_user(user):
    """Display one user's failed login count and associated IPs."""
    failures = failed_events()
    groups = group_by_user(failures)
    counts = count_by_ip(failures)

    if user not in groups:
        print(f"No failures for {user}.")
        return

    user_ips = groups[user]
    total = sum(
        1 for event in failures if event[2] == user
    )

    print(
        f"{user}: {total} failures from "
        + ", ".join(user_ips)
    )


def show_blocked():
    """Display block-listed IP addresses that appear in the log."""
    seen_ips = {event[3] for event in LOG}

    blocked_seen = sorted(
        ip for ip in BLOCKLIST if ip in seen_ips
    )

    print("Block-listed IPs seen:", ", ".join(blocked_seen))


def watch(ip):
    """Add an IP to the watchlist and display its event count."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        counts = count_by_ip(LOG)
        event_count = counts.get(ip, 0)

        print(f"Watching {ip}: {event_count} events")

    print("Watchlist:", ", ".join(sorted(watchlist)))


def show_menu():
    """Display the IOC Tracker menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


# Main program: display the menu and process user choices.

while True:
    show_menu()

    choice = input("Choice: ").strip()

    if choice == "1":
        show_summary()

    elif choice == "2":
        show_counts()

    elif choice == "3":
        user = input("User: ").strip()
        show_user(user)

    elif choice == "4":
        show_blocked()

    elif choice == "5":
        ip = input("IP: ").strip()
        watch(ip)

    elif choice.lower() == "q":
        print("Bye.")
        break

    else:
        print("Unknown choice.")
