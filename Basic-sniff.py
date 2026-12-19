from scapy.all import sniff, IP, TCP
PROTOCOLS = {0: "HOPOPT", 1: "ICMP", 2: "IGMP", 4: "IPv4", 6: "TCP", 17: "UDP", 41: "IPv6", 47: "GRE", 50: "ESP", 51: "AH", 58: "IPv6-ICMP", 59: "IPv6-NoNxt"}
def test(pkt):
    if pkt.haslayer(IP):
         protocol = PROTOCOLS.get(pkt[IP].proto, "Unknown")
        print("from", pkt[IP].src, "to", pkt[IP].dst, "Protocol=", protocol)
sniff(prn=test, count=10)
