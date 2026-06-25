"""Bulk messaging with CSV/JSON contacts"""

import csv
import json
import time
import os
from config import CONTACTS_CSV, CONTACTS_JSON, DELAY_BETWEEN_MSGS
from message_sender import send_message_now
from template_manager import apply_template
from utils import print_info, print_error, print_success, print_warning


def load_contacts_csv(path=CONTACTS_CSV):
    if not os.path.exists(path):
        print_error(f"File not found: {path}")
        return []
    contacts = []
    with open(path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            contacts.append(row)
    return contacts


def load_contacts_json(path=CONTACTS_JSON):
    if not os.path.exists(path):
        print_error(f"File not found: {path}")
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def send_bulk(template_text, source="csv"):
    """Send bulk messages by replacing template variables for each contact."""
    if source == "csv":
        contacts = load_contacts_csv()
    else:
        contacts = load_contacts_json()

    if not contacts:
        print_error("No contacts loaded.")
        return

    print_info(f"Loaded {len(contacts)} contacts from {source.upper()}.")
    confirm = input("Proceed to send bulk messages? (y/n): ").strip().lower()
    if confirm != "y":
        print_warning("Bulk send cancelled.")
        return

    success_count, fail_count = 0, 0
    for i, contact in enumerate(contacts, 1):
        phone = contact.get("phone") or contact.get("number")
        if not phone:
            print_error(f"Skipped contact {i}: no phone field")
            fail_count += 1
            continue

        personalized = apply_template(template_text, contact)
        print_info(f"[{i}/{len(contacts)}] Sending to {phone}")

        ok = send_message_now(phone, personalized, skip_duplicate_check=False)
        if ok:
            success_count += 1
        else:
            fail_count += 1

        if i < len(contacts):
            time.sleep(DELAY_BETWEEN_MSGS)

    print_success(f"Bulk complete. Sent: {success_count}, Failed: {fail_count}")