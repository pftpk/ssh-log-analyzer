import re

counts = {}

with open("samples/auth_sample.log", "r", encoding="utf-8") as log_file:
    for line in log_file:
        if "Failed password" in line:
            match = re.search(r"from (\S+) port", line)
            if match:
                ip = match.group(1)
                counts[ip] = counts.get(ip, 0) + 1

print(counts)