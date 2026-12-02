
import re
from collections import Counter

log_pattern = re.compile(
    r'^(\d{1,3}(?:\.\d{1,3}){3}).*?"[A-Z]+\s+\S+\s+HTTP/\d\.\d"\s+(\d{3})\s+\d+$'
)

status_counts = Counter()
failed_by_ip = Counter()
unique_ips = set()

total_lines = 0
total_requests = 0
unmatched_lines = 0
failed_attempts = 0

with open("access_logs.txt", "r") as file:
    for line in file:
        total_lines += 1

        
        match = log_pattern.match(line.strip())

        if not match:
            unmatched_lines += 1
            continue

        ip = match.group(1)
        status = int(match.group(2))

        total_requests += 1
        unique_ips.add(ip)
        status_counts[status] += 1

        if status in (401, 403):
            failed_by_ip[ip] += 1
            failed_attempts += 1

print("\n========== SOC LOG ANALYSIS ==========")

print(f"Total Log Lines       : {total_lines}")
print(f"Parsed Requests       : {total_requests}")
print(f"Unmatched Lines       : {unmatched_lines}")
print(f"Unique IP Addresses   : {len(unique_ips)}")
print(f"Failed Attempts       : {failed_attempts}")

print("\nHTTP STATUS FREQUENCY")
print("-------------------------------------")

for status, count in sorted(status_counts.items()):
    print(f"HTTP {status}              : {count}")

print("\nTOP 3 IPs WITH FAILED ATTEMPTS")
print("-------------------------------------")

for ip, count in failed_by_ip.most_common(3):
    print(f"{ip:<20} : {count}")

print("=====================================")
