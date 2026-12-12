import re
import argparse

FAILURE_THRESHOLD = 5

def extract_ip(line):
    """Return the source IP of a failed login line, or None."""
    if "Failed password" not in line:
        return None
    match = re.search(r"from (\S+) port", line)
    if match:
        return match.group(1)
    return None

def count_failures(path):
    """Read the log file and count failed attempts per IP."""
    counts = {}
    with open(path, "r", encoding="utf-8") as log_file:
        for line in log_file:
            ip = extract_ip(line)
            if ip:
                counts[ip] = counts.get(ip, 0) + 1
    return counts

def print_report(counts, threshold):
    """Print a table of IPs sorted by number of failures."""
    print(f"{'IP address':<20}{'Failures':<10}Status")
    for ip, failures in sorted(counts.items(), key=lambda pair: pair[1], reverse=True):
        status = "SUSPICIOUS" if failures > threshold else "ok"
        print(f"{ip:<20}{failures:<10}{status}")

def main():
    parser = argparse.ArgumentParser(
        description="Analyze SSH auth logs and flag possible brute-force attempts."
    )
    parser.add_argument("logfile", help="path to the auth log file")
    parser.add_argument(
        "--threshold",
        type=int,
        default=FAILURE_THRESHOLD,
        help="failures above this number are flagged as suspicious",
    )
    args = parser.parse_args()

    counts = count_failures(args.logfile)
    print_report(counts, args.threshold)

if __name__ == "__main__":
    main()