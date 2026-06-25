"""Scheduling messages using built-in scheduling"""

from datetime import datetime
from message_sender import send_scheduled_message
from utils import print_error, print_info


def schedule_message_ui():
    print_info("Schedule a message (24-hour format)")
    phone = input("Phone (with country code, e.g., +911234567890): ").strip()
    message = input("Message: ").strip()
    time_str = input("Time (HH:MM): ").strip()

    try:
        hour, minute = map(int, time_str.split(":"))
        if not (0 <= hour < 24 and 0 <= minute < 60):
            raise ValueError("Invalid time range")
    except Exception as e:
        print_error(f"Invalid time format: {e}")
        return

    # Ensure future time
    now = datetime.now()
    if hour < now.hour or (hour == now.hour and minute <= now.minute + 1):
        print_error("Please choose a time at least 2 minutes in the future.")
        return

    send_scheduled_message(phone, message, hour, minute)