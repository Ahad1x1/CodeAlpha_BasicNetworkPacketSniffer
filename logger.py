"""
logger.py
Handles packet logging.
"""

import csv
import os
from datetime import datetime

CSV_FILE = "output/packets.csv"
LOG_FILE = "output/packets.log"


# Create CSV file if it doesn't exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Time",
            "Source IP",
            "Destination IP",
            "Protocol",
            "Source Port",
            "Destination Port",
            "Packet Length"
        ])


def save_csv(src_ip, dst_ip, protocol, sport, dport, length):

    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            src_ip,
            dst_ip,
            protocol,
            sport,
            dport,
            length
        ])


def save_log(message):

    with open(LOG_FILE, "a") as file:

        file.write(
            f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n"
        )