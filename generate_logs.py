
import random
from datetime import datetime, timedelta

ips = [
    "192.0.2.10",
    "192.0.2.15",
    "192.0.2.20",
    "198.51.100.10",
    "198.51.100.15",
    "203.0.113.10",
    "203.0.113.15",
    "203.0.113.20",
    "192.0.2.25",
    "198.51.100.20"
]

statuses = [200, 401, 403]
weights = [60, 25, 15]

start_time = datetime(2026, 12, 2, 10, 0, 0)

with open("access_logs.txt", "w") as file:
    for i in range(500):
        ip = random.choice(ips)
        status = random.choices(statuses, weights=weights)[0]
        timestamp = start_time + timedelta(seconds=i * 10)
        size = random.randint(100, 2000)

        log = (
            f'{ip} - - '
            f'[{timestamp.strftime("%d/%b/%Y:%H:%M:%S")}] '
            f'"POST /login HTTP/1.1" '
            f'{status} {size}\n'
        )

        file.write(log)

print("500 synthetic log entries generated successfully.")
print("File created: access_logs.txt")
