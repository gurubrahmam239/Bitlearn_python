
"""
➔	Regular Expression Challenge (IP Address Extractor)
Write a Python function that uses a regular expression to extract all unique IPv4 addresses from the log file. Some log messages include IP addresses (e.g., “Ping to server 192.168.1.100 succeeded”). Return a list of unique IP addresses found.
Challenge: Ensure your regex correctly matches typical IPv4 formats and does not capture invalid patterns.
"""
import re

def get_ips(file_name):
    ips = set()

    with open(file_name, "r") as file:
        for line in file:
            found = re.findall(r'\d+\.\d+\.\d+\.\d+', line)

            for ip in found:
                ips.add(ip)

    return list(ips)

print(get_ips("log.txt"))