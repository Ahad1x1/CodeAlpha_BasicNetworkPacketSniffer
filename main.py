"""
main.py
Main entry point of the application.
"""

from colorama import init, Fore

from filters import get_filter
from statistics import PacketStatistics
from sniffer import start_sniffer
from config import APP_NAME, VERSION

init(autoreset=True)


def main():

    print(Fore.GREEN + "=" * 60)
    print(Fore.YELLOW + f"{APP_NAME}")
    print(Fore.CYAN + f"Version {VERSION}")
    print(Fore.GREEN + "=" * 60)

    packet_filter = get_filter()

    stats = PacketStatistics()

    try:

        start_sniffer(packet_filter, stats)

    except KeyboardInterrupt:

        print("\n\nCapture Stopped Successfully.")

        stats.display()

        print("\nThank you for using the Packet Sniffer.")


if __name__ == "__main__":
    main()