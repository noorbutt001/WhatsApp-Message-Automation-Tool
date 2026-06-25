"""Logging system for messages"""

import csv
import os
from datetime import datetime
from config import LOG_FILE
from utils import print_info


def init_log():
    """Initialize log file with headers if not exists."""
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Phone", "Message", "Status", "Remarks"])


def log_message(phone, message, status, remarks=""):
    """Append a log entry."""
    init_log()
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            phone,
            message[:100],   # Truncate long messages
            status,
            remarks
        ])


def view_logs(limit=20):
    """Display recent message logs."""
    if not os.path.exists(LOG_FILE):
        print_info("No logs found yet.")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        reader = list(csv.reader(f))

    if len(reader) <= 1:
        print_info("Log file is empty.")
        return

    headers = reader[0]
    rows = reader[1:][-limit:]

    print(f"\n{'-'*100}")
    print(f"{headers[0]:<20} {headers[1]:<18} {headers[3]:<10} {headers[2][:40]:<40}")
    print(f"{'-'*100}")
    for row in rows:
        print(f"{row[0]:<20} {row[1]:<18} {row[3]:<10} {row[2][:40]:<40}")
    print(f"{'-'*100}")
    print(f"Showing last {len(rows)} of {len(reader)-1} entries.\n")


def already_sent(phone, message):
    """Check if same message was sent to same number to avoid duplicates."""
    if not os.path.exists(LOG_FILE):
        return False
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader, None)
        for row in reader:
            if len(row) >= 4 and row[1] == phone and row[2] == message[:100] and row[3] == "Sent":
                return True
    return False