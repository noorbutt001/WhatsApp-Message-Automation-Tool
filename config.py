"""Configuration constants for the WhatsApp Automation Tool"""

import os

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Ensure data folder exists
os.makedirs(DATA_DIR, exist_ok=True)

# File paths
CONTACTS_CSV = os.path.join(DATA_DIR, "contacts.csv")
CONTACTS_JSON = os.path.join(DATA_DIR, "contacts.json")
TEMPLATES_FILE = os.path.join(DATA_DIR, "templates.json")
LOG_FILE = os.path.join(DATA_DIR, "message_logs.csv")

# Message settings
WAIT_TIME = 20          # Seconds to wait for WhatsApp Web to load
TAB_CLOSE = True        # Auto close tab after sending
CLOSE_TIME = 5          # Time before closing tab
RETRY_ATTEMPTS = 2      # Retry attempts for failed messages
DELAY_BETWEEN_MSGS = 8  # Delay between bulk messages (seconds)