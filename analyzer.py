"""
analyzer.py
Analyzes captured packets.
"""

from scapy.all import (
    IP,
    TCP,
    UDP,
    ICMP,
    Ether,
    ARP,
    DNS,
    Raw
)

from colorama import Fore
from datetime import datetime

from logger import save_csv, save_log


def analyze_packet(packet, stats):

    protocol = "OTHER"

    src_ip = "-"
    dst_ip = "-"

    src_mac = "-"
    dst_mac = "-"

    sport = "-"
    dport = "-"

    payload = "-"

    packet_length = len(packet)

    # ----------------------------
    # MAC Addresses
    # ----------------------------

    if packet.haslayer(Ether):

        src_mac = packet[Ether].src
        dst_mac = packet[Ether].dst

    # ----------------------------
    # ARP
    # ----------------------------

    if packet.haslayer(ARP):

        protocol = "ARP"

        src_ip = packet[ARP].psrc
        dst_ip = packet[ARP].pdst

    # ----------------------------
    # IP
    # ----------------------------

    elif packet.haslayer(IP):

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        # TCP
        if packet.haslayer(TCP):

            protocol = "TCP"

            sport = packet[TCP].sport
            dport = packet[TCP].dport

            if dport == 80 or sport == 80:
                protocol = "HTTP"

            elif dport == 443 or sport == 443:
                protocol = "HTTPS"

        # UDP
        elif packet.haslayer(UDP):

            protocol = "UDP"

            sport = packet[UDP].sport
            dport = packet[UDP].dport

            if sport == 53 or dport == 53:
                protocol = "DNS"

        # ICMP
        elif packet.haslayer(ICMP):

            protocol = "ICMP"

    # ----------------------------
    # Payload
    # ----------------------------

    if packet.haslayer(Raw):

        try:
            payload = packet[Raw].load[:50]

        except:

            payload = "-"

    # ----------------------------
    # Update Statistics
    # ----------------------------

    stats.update(protocol)

    # ----------------------------
    # Save Files
    # ----------------------------

    save_csv(
        src_ip,
        dst_ip,
        protocol,
        sport,
        dport,
        packet_length
    )

    save_log(
        f"{protocol} Packet Captured"
    )

    # ----------------------------
    # Display
    # ----------------------------

    print(Fore.CYAN + "=" * 70)

    print(Fore.YELLOW +
          f"Time : {datetime.now().strftime('%H:%M:%S')}")

    print(Fore.WHITE +
          f"Source MAC      : {src_mac}")

    print(Fore.WHITE +
          f"Destination MAC : {dst_mac}")

    print(Fore.GREEN +
          f"Source IP       : {src_ip}")

    print(Fore.GREEN +
          f"Destination IP  : {dst_ip}")

    print(Fore.MAGENTA +
          f"Protocol        : {protocol}")

    print(Fore.BLUE +
          f"Source Port     : {sport}")

    print(Fore.BLUE +
          f"Destination Port: {dport}")

    print(Fore.CYAN +
          f"Packet Length   : {packet_length} bytes")

    print(Fore.RED +
          f"Payload         : {payload}")

    print(Fore.CYAN + "=" * 70)
    print()