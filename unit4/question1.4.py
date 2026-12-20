# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

# 1. Generate server.log
logs = [
    "2026-12-18 09:00:01 INFO Server started successfully",
    "2026-12-18 09:01:02 INFO User logged in",
    "2026-12-18 09:02:10 WARNING High memory usage detected",
    "2026-12-18 09:03:15 ERROR Database connection failed",
    "2026-12-18 09:04:20 INFO Database connection restored",
    "2026-12-18 09:05:25 INFO User logged out",
    "2026-12-18 09:06:30 WARNING CPU usage is high",
    "2026-12-18 09:07:35 ERROR File not found",
    "2026-12-18 09:08:40 INFO Request processed successfully",
    "2026-12-18 09:09:45 INFO Server running normally",
    "2026-12-18 09:10:50 WARNING Disk space is low",
    "2026-12-18 09:11:55 ERROR Network connection failed",
    "2026-12-18 09:12:10 INFO User logged in",
    "2026-12-18 09:13:15 INFO Request processed successfully",
    "2026-12-18 09:14:20 WARNING High memory usage detected",
    "2026-12-18 09:15:25 ERROR Database connection failed",
    "2026-12-18 09:16:30 INFO Backup completed successfully",
    "2026-12-18 09:17:35 INFO Server running normally",
    "2026-12-18 09:18:40 WARNING Disk space is low",
    "2026-12-18 09:19:45 ERROR Application stopped unexpectedly"
]

with open("server.log", "w") as file:
    file.write("\n".join(logs))

# 2. Read and analyze server.log
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
words = re.findall(r'\b[\w-]+\b', content)
characters = len(content)

# Count severity levels
severity = Counter()
for line in lines:
    for level in ["INFO", "WARNING", "ERROR"]:
        if re.search(r'\b' + level + r'\b', line):
            severity[level] += 1

# Top 5 frequent words (excluding severity labels)
filtered_words = [
    word.lower() for word in words
    if word.upper() not in ["INFO", "WARNING", "ERROR"]
]
top_words = Counter(filtered_words).most_common(5)

# 3. Write report.txt
with open("report.txt", "w") as file:
    file.write("========== SERVER LOG REPORT ==========\n")
    file.write(f"Total Lines: {len(lines)}\n")
    file.write(f"Total Words: {len(words)}\n")
    file.write(f"Total Characters: {characters}\n")

    file.write("\nSeverity Count:\n")
    for level in ["INFO", "WARNING", "ERROR"]:
        file.write(f"{level}: {severity[level]}\n")

    file.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        file.write(f"{word}: {count}\n")

    file.write("=======================================\n")

# 4. Append execution timestamp to audit.txt
with open("audit.txt", "a") as file:
    file.write("Executed at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S") + "\n")

print("Server log created successfully!")
print("Report generated in report.txt")
print("Execution timestamp added to audit.txt")
