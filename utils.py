"""Utility helper functions"""

import re
import phonenumbers
from colorama import Fore, Style, init

init(autoreset=True)


def print_success(msg):
    print(f"{Fore.GREEN}✅ {msg}{Style.RESET_ALL}")


def print_error(msg):
    print(f"{Fore.RED}❌ {msg}{Style.RESET_ALL}")


def print_info(msg):
    print(f"{Fore.CYAN}ℹ  {msg}{Style.RESET_ALL}")


def print_warning(msg):
    print(f"{Fore.YELLOW}⚠  {msg}{Style.RESET_ALL}")


def print_header(title):
    print(f"\n{Fore.MAGENTA}{'='*55}")
    print(f"{title.center(55)}")
    print(f"{'='*55}{Style.RESET_ALL}")


def validate_phone(phone):
    """Validate phone number with country code."""
    try:
        phone = str(phone).strip().replace(" ", "").replace("-", "")
        if not phone.startswith("+"):
            return False, "Phone number must start with '+' and country code"
        parsed = phonenumbers.parse(phone, None)
        if not phonenumbers.is_valid_number(parsed):
            return False, "Invalid phone number"
        return True, phone
    except Exception as e:
        return False, f"Phone validation error: {e}"


def check_internet():
    """Check internet connectivity."""
    import socket
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        return True
    except OSError:
        return False


def preview_message(phone, message):
    """Show message preview before sending."""
    print_header("MESSAGE PREVIEW")
    print(f"{Fore.YELLOW}To:      {Style.RESET_ALL}{phone}")
    print(f"{Fore.YELLOW}Message: {Style.RESET_ALL}{message}")
    print(f"{Fore.MAGENTA}{'='*55}{Style.RESET_ALL}")
    confirm = input("Send this message? (y/n): ").strip().lower()
    return confirm == "y"