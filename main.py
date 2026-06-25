"""
WhatsApp Message Automation Tool
Main CLI Menu
"""

from utils import print_header, print_info, print_error, print_success, preview_message
from message_sender import send_message_now
from bulk_messenger import send_bulk
from template_manager import list_templates, add_template, apply_template
from scheduler import schedule_message_ui
from logger import view_logs, init_log


def menu():
    print_header("WHATSAPP AUTOMATION TOOL")
    print("1. Send Single Message")
    print("2. Bulk Messaging (CSV/JSON)")
    print("3. Use / Manage Templates")
    print("4. Schedule Message")
    print("5. View Message Logs")
    print("6. Exit")
    return input("\nChoose an option (1-6): ").strip()


def handle_send_single():
    phone = input("Phone (with country code, e.g., +911234567890): ").strip()
    message = input("Message: ").strip()
    if not message:
        print_error("Message cannot be empty.")
        return
    if preview_message(phone, message):
        send_message_now(phone, message)
    else:
        print_info("Sending cancelled.")


def handle_template_menu():
    print("\n1. List templates")
    print("2. Add new template")
    print("3. Send message using template")
    choice = input("Choose: ").strip()

    if choice == "1":
        list_templates()
    elif choice == "2":
        add_template()
    elif choice == "3":
        templates = list_templates()
        if not templates:
            return
        name = input("Template name to use: ").strip()
        if name not in templates:
            print_error("Template not found.")
            return
        phone = input("Phone: ").strip()
        # Ask for variables
        import re
        vars_in_template = re.findall(r"\{(\w+)\}", templates[name])
        variables = {}
        for v in vars_in_template:
            variables[v] = input(f"Enter value for '{v}': ").strip()
        final_msg = apply_template(templates[name], variables)
        if preview_message(phone, final_msg):
            send_message_now(phone, final_msg)
    else:
        print_error("Invalid choice.")


def handle_bulk():
    print("\n1. Load from CSV")
    print("2. Load from JSON")
    src = input("Choose: ").strip()
    source = "csv" if src == "1" else "json"

    templates = list_templates()
    if not templates:
        return
    name = input("Template name to use: ").strip()
    if name not in templates:
        print_error("Template not found.")
        return
    send_bulk(templates[name], source=source)


def main():
    init_log()
    while True:
        choice = menu()
        if choice == "1":
            handle_send_single()
        elif choice == "2":
            handle_bulk()
        elif choice == "3":
            handle_template_menu()
        elif choice == "4":
            schedule_message_ui()
        elif choice == "5":
            view_logs()
        elif choice == "6":
            print_success("Goodbye! 👋")
            break
        else:
            print_error("Invalid choice. Please try 1-6.")


if __name__ == "__main__":
    main()