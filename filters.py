"""
filters.py
Handles protocol filter selection.
"""


def get_filter():
    print("\n" + "=" * 50)
    print("        PACKET FILTER MENU")
    print("=" * 50)
    print("1. Capture All Packets")
    print("2. TCP")
    print("3. UDP")
    print("4. ICMP (Ping)")
    print("5. DNS")
    print("6. HTTP")
    print("7. HTTPS")
    print("=" * 50)

    choice = input("Enter your choice (1-7): ")

    filters = {
        "1": None,
        "2": "tcp",
        "3": "udp",
        "4": "icmp",
        "5": "udp port 53",
        "6": "tcp port 80",
        "7": "tcp port 443"
    }

    return filters.get(choice, None)