"""
sniffer.py
Captures packets and sends them to analyzer.
"""

from scapy.all import sniff
from analyzer import analyze_packet


def start_sniffer(packet_filter, stats):

    print("\n" + "=" * 60)
    print("Starting Packet Capture...")
    print("Press CTRL + C to stop.")
    print("=" * 60 + "\n")

    sniff(
        filter=packet_filter,
        prn=lambda packet: analyze_packet(packet, stats),
        store=False
    )