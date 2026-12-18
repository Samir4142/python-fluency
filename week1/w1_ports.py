PORT_NAMES = {
    20: "FTP-Data",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    67: "DHCP",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
}


def map_ports(ports):
    result = []
    for port in ports:
        result.append(PORT_NAMES.get(port, "Unknown"))
    return result
