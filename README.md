# CodeAlpha_NetworkSniffer
# Basic Network Packet Sniffer

A lightweight Python-based network packet sniffer built with **Scapy**. This project captures and analyzes network packets in real time, displaying useful information such as source and destination IP addresses, protocols, and TCP port numbers.

Developed as a hands-on cybersecurity learning project to explore network traffic analysis and packet inspection.

## Features

- Real-time network packet capture.
- IP packet identification.
- Source and destination IP address extraction.
- TCP packet detection.
- Source and destination TCP port identification.
- Console-based packet information display.

## Technologies Used

- **Python 3**
- **Scapy** – Packet manipulation and network traffic analysis.

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/CodeAlpha_NetworkSniffer.git
cd CodeAlpha_NetworkSniffer
```

**2. Install dependencies**

```bash
pip install scapy
```

## Usage

Run the script with administrator or root privileges to allow packet capture.

**Windows (PowerShell):**

```powershell
python Basic-sniff.py
```

**Linux:**

```bash
sudo python3 Basic-sniff.py
```

Once running, the sniffer captures packets and displays the available packet information in the terminal.

## Example Output

```text
Source IP: 192.168.1.10
Destination IP: 142.250.184.14
Source Port: 54321
Destination Port: 443
```

*Example output for illustrative purposes.*

## Project Purpose

This project was developed to strengthen practical understanding of:

- Network communication and packet structure.
- IP and TCP protocols.
- Network traffic monitoring.
- Python programming with Scapy.
- Fundamentals of network security.

## Disclaimer

This tool is intended for educational purposes and authorized network monitoring only.

Only capture network traffic on networks and devices you own or have explicit permission to monitor.

## Author

**Wissam Hijaz**

Computer Science Student | Cybersecurity Enthusiast

[GitHub](https://github.com/WissamHijaz)
