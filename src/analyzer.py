import re

FAILURE_THRESHOLD = 5

counts = {}

with open("samples/auth_sample.log", "r", encoding="utf-8") as log_file:
    for line in log_file:
        if "Failed password" in line:
            match = re.search(r"from (\S+) port", line)
            if match:
                ip = match.group(1)
                counts[ip] = counts.get(ip, 0) + 1

print(f"{'IP address':<20}{'Failures':<10}Status")

for ip, failures in sorted(counts.items(), key=lambda pair: pair[1], reverse=True):
    status = "SUSPICIOUS" if failures > FAILURE_THRESHOLD else "ok"
    print(f"{ip:<20}{failures:<10}{status}")