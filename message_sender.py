"""Core WhatsApp message sending logic"""

import pywhatkit as kit
import time
from datetime import datetime, timedelta
from config import WAIT_TIME, TAB_CLOSE, CLOSE_TIME, RETRY_ATTEMPTS
from utils import validate_phone, check_internet, print_success, print_error, print_warning
from logger import log_message, already_sent


def send_message_now(phone, message, skip_duplicate_check=False):
    """Send a WhatsApp message instantly."""
    # Validate phone
    valid, result = validate_phone(phone)
    if not valid:
        print_error(result)
        log_message(phone, message, "Failed", result)
        return False
    phone = result

    # Check internet
    if not check_internet():
        print_error("No internet connection!")
        log_message(phone, message, "Failed", "No internet")
        return False

    # Duplicate check
    if not skip_duplicate_check and already_sent(phone, message):
        print_warning(f"Duplicate message to {phone} skipped.")
        log_message(phone, message, "Skipped", "Duplicate")
        return False

    # Retry logic
    for attempt in range(1, RETRY_ATTEMPTS + 1):
        try:
            print_warning(f"Sending message... (Attempt {attempt})")
            kit.sendwhatmsg_instantly(
                phone_no=phone,
                message=message,
                wait_time=WAIT_TIME,
                tab_close=TAB_CLOSE,
                close_time=CLOSE_TIME
            )
            print_success(f"Message sent to {phone}")
            log_message(phone, message, "Sent", f"Attempt {attempt}")
            return True
        except Exception as e:
            print_error(f"Attempt {attempt} failed: {e}")
            if attempt == RETRY_ATTEMPTS:
                log_message(phone, message, "Failed", str(e))
                return False
            time.sleep(3)
    return False


def send_scheduled_message(phone, message, hour, minute):
    """Schedule message at a specific HH:MM (24-hour format)."""
    valid, result = validate_phone(phone)
    if not valid:
        print_error(result)
        return False
    phone = result

    if not check_internet():
        print_error("No internet connection!")
        return False

    try:
        print_warning(f"Message scheduled for {hour:02d}:{minute:02d}")
        kit.sendwhatmsg(
            phone_no=phone,
            message=message,
            time_hour=hour,
            time_min=minute,
            wait_time=WAIT_TIME,
            tab_close=TAB_CLOSE,
            close_time=CLOSE_TIME
        )
        print_success(f"Message scheduled to {phone} at {hour:02d}:{minute:02d}")
        log_message(phone, message, "Scheduled", f"At {hour:02d}:{minute:02d}")
        return True
    except Exception as e:
        print_error(f"Scheduling failed: {e}")
        log_message(phone, message, "Failed", str(e))
        return False