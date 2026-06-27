"""
statistics.py
Tracks packet statistics.
"""


class PacketStatistics:

    def __init__(self):
        self.total = 0
        self.tcp = 0
        self.udp = 0
        self.icmp = 0
        self.other = 0

    def update(self, protocol):

        self.total += 1

        if protocol == "TCP":
            self.tcp += 1

        elif protocol == "UDP":
            self.udp += 1

        elif protocol == "ICMP":
            self.icmp += 1

        else:
            self.other += 1

    def display(self):

        print("\n" + "=" * 50)
        print("PACKET STATISTICS")
        print("=" * 50)
        print(f"Total Packets : {self.total}")
        print(f"TCP           : {self.tcp}")
        print(f"UDP           : {self.udp}")
        print(f"ICMP          : {self.icmp}")
        print(f"Other         : {self.other}")
        print("=" * 50)