# Name: Shailesh Kumar Pandit
# Roll No: 11327
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

sample_logs = [
    "2026-12-18 09:00:00 INFO Server started successfully",
    "2026-12-18 09:01:00 INFO User login completed",
    "2026-12-18 09:02:00 WARNING High memory usage detected",
    "2026-12-18 09:03:00 ERROR Database connection failed",
    "2026-12-18 09:04:00 INFO Request processed successfully",
    "2026-12-18 09:05:00 INFO Cache refreshed",
    "2026-12-18 09:06:00 WARNING Disk space is low",
    "2026-12-18 09:07:00 ERROR File not found",
    "2026-12-18 09:08:00 INFO Backup started",
    "2026-12-18 09:09:00 INFO Backup completed",
    "2026-12-18 09:10:00 WARNING Slow response detected",
    "2026-12-18 09:11:00 INFO Health check passed",
    "2026-12-18 09:12:00 ERROR Network timeout",
    "2026-12-18 09:13:00 INFO User logout completed",
    "2026-12-18 09:14:00 INFO Server running normally",
    "2026-12-18 09:15:00 WARNING CPU usage is high",
    "2026-12-18 09:16:00 INFO Request processed successfully",
    "2026-12-18 09:17:00 ERROR Permission denied",
    "2026-12-18 09:18:00 INFO Cache refreshed",
    "2026-12-18 09:19:00 INFO Server stopped safely"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
words = []
for line in lines:
    for level in severity:
        if f" {level} " in line:
            severity[level] += 1
    words.extend(re.findall(r"[A-Za-z]+", line.lower()))

total_chars = sum(len(line) for line in lines)
top_words = Counter(words).most_common(5)
report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {len(words)}",
    f"Total characters: {total_chars}",
    f"INFO: {severity['INFO']}",
    f"WARNING: {severity['WARNING']}",
    f"ERROR: {severity['ERROR']}",
    "Top 5 frequent words:"
]
report.extend(f"{word}: {count}" for word, count in top_words)

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report) + "\n")

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Executed at: {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("Created server.log, report.txt and updated audit.txt")
