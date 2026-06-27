# Advanced Network Packet Sniffer

A Python-based network traffic analysis tool designed to capture, inspect, and monitor live network packets in real time.

The application leverages **Scapy** for packet capturing and analysis, providing detailed insights into network communication by extracting protocol information, IP addresses, MAC addresses, payload data, and packet statistics. Captured packets can be filtered, analyzed, and exported for further investigation.

---

# Features

### Packet Capture

* Real-time network packet capture
* Continuous traffic monitoring
* Interactive protocol filtering

### Protocol Analysis

* TCP detection
* UDP detection
* ICMP detection
* DNS monitoring
* HTTP identification
* HTTPS identification
* ARP packet analysis

### Packet Inspection

* Source IP Address
* Destination IP Address
* Source MAC Address
* Destination MAC Address
* Source Port
* Destination Port
* Packet Length
* Packet Payload
* Timestamp Information

### Logging & Export

* CSV export support
* Log file generation
* Persistent packet records
* Packet statistics dashboard

### User Experience

* Colorized terminal output
* Interactive menu system
* Organized modular architecture
* Clean and readable interface

---

# Technologies Used

* Python 3
* Scapy
* Colorama
* CSV
* Socket Programming Concepts
* Networking Protocols

Protocols supported:

* TCP
* UDP
* ICMP
* ARP
* DNS
* HTTP
* HTTPS

---

# Project Structure

```text
AdvancedNetworkPacketSniffer/

├── analyzer.py
├── config.py
├── filters.py
├── logger.py
├── main.py
├── sniffer.py
├── statistics.py

├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore

├── output/
│   ├── packets.csv
│   └── packets.log

└── screenshots/
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/Ahad1x1/CodeAlpha_AdvanceNetworkPacketSniffer
```

Navigate to the project directory

```bash
cd advanced-network-packet-sniffer
```

Create a virtual environment

```bash
python3 -m venv venv
```

Activate the virtual environment

Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Execute the program

```bash
sudo python3 main.py
```

or

```bash
sudo venv/bin/python main.py
```

---

# Filter Menu

The application supports protocol-based filtering.

```text
1. Capture All Packets

2. TCP

3. UDP

4. ICMP

5. DNS

6. HTTP

7. HTTPS
```

---

# Testing

Generate traffic using:

ICMP

```bash
ping google.com
```

DNS

```bash
nslookup google.com
```

HTTPS

```bash
curl https://google.com
```

HTTP

```bash
curl http://example.com
```

---

# Sample Output

```text
======================================================================

Time : 16:19:02

Source MAC      : 08:00:27:4a:12:dd

Destination MAC : ff:ff:ff:ff:ff:ff

Source IP       : 192.168.18.1

Destination IP  : 239.255.255.250

Protocol        : UDP

Source Port     : 49864

Destination Port: 1900

Packet Length   : 174 bytes

Payload         : b'...'

======================================================================
```

---

# Output Files

Captured packet information is automatically stored inside:

### CSV Export

```text
output/packets.csv
```

### Packet Logs

```text
output/packets.log
```

Example CSV:

```text
Time,Source IP,Destination IP,Protocol,Source Port,Destination Port,Packet Length

2026-06-27 16:30:10,192.168.18.5,142.250.182.14,HTTPS,52314,443,74
```

---

# Packet Statistics

The application maintains protocol statistics during execution.

Example:

```text
==================================================

PACKET STATISTICS

==================================================

Total Packets : 125

TCP : 78

UDP : 31

ICMP : 11

Other : 5

==================================================
```

---


# Screenshots

## Main Menu

![Main Menu](screenshots/menu.png)

---

## Packet Capture

![Packet Capture](screenshots/capture.png)

---

## Packet Statistics

![Statistics](screenshots/statistics.png)

---

## CSV Output

![CSV Output](screenshots/csv_output.png)

---

## Log File

![Logs](screenshots/logs.png)







---

# Applications

This project can be used for:

* Network Traffic Monitoring
* Protocol Analysis
* Educational Demonstrations
* Packet Inspection
* Security Research
* Troubleshooting Network Issues
* Learning Cybersecurity Fundamentals

---

# Future Enhancements

Potential improvements include:

* Interface Selection
* PCAP File Export
* Graphical Dashboard
* Real-Time Charts
* GeoIP Lookup
* Intrusion Detection Features
* Packet Search Capability
* Web-Based Monitoring Interface

---

# License

This project is licensed under the MIT License.

See the LICENSE file for additional details.

---

# Author

ABDUL AHAD

Cybersecurity Enthusiast

Python Developer

Network Security Learner
