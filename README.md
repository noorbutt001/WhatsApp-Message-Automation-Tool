## Project structure 
whatsapp_automation/
│
├── main.py                  # Entry point with CLI menu
├── config.py                # Configuration constants
├── message_sender.py        # Core message sending logic
├── bulk_messenger.py        # Bulk messaging handler
├── template_manager.py      # Template management
├── scheduler.py             # Message scheduling
├── logger.py                # Logging system
├── utils.py                 # Utility/helper functions
├── gui.py                   # Optional Tkinter GUI
│
├── data/
│   ├── contacts.csv         # Sample contacts
│   ├── contacts.json        # Sample contacts (JSON)
│   ├── templates.json       # Saved templates
│   └── message_logs.csv     # Auto-generated logs
│
└── requirements.txt
# WhatsApp Message Automation Tool

## Overview

The WhatsApp Message Automation Tool is a Python-based application designed to automate WhatsApp messaging using WhatsApp Web. The system supports sending single messages, bulk messaging, message templates, scheduled messages, logging, and a graphical user interface (GUI).

This project is useful for educational institutions, businesses, marketing campaigns, event notifications, and customer communication.

---

## Features

✅ Send Single WhatsApp Messages

✅ Bulk Messaging using CSV Files

✅ Bulk Messaging using JSON Files

✅ Message Templates with Dynamic Variables

✅ Schedule Messages for Future Delivery

✅ Message Logging System

✅ Duplicate Message Prevention

✅ Internet Connectivity Check

✅ Phone Number Validation

✅ Automatic Retry on Failure

✅ Colored Command Line Interface (CLI)

✅ Tkinter-based Graphical User Interface (GUI)

---

## Technologies Used

* Python 3.x
* SQLite (Optional for future enhancement)
* PyWhatKit
* Selenium
* Pandas
* Schedule
* Colorama
* PhoneNumbers
* Tkinter

---

---

## Installation

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd whatsapp_automation
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

### Command Line Version

```bash
python main.py
```

### GUI Version

```bash
python gui.py
```

---

## How It Works

### Send Single Message

1. Enter recipient phone number with country code.
2. Enter message text.
3. Preview message.
4. Confirm sending.
5. Message is delivered through WhatsApp Web.

### Bulk Messaging

1. Load contacts from CSV or JSON file.
2. Select a template.
3. Replace dynamic variables automatically.
4. Send personalized messages to all contacts.

### Message Scheduling

1. Enter recipient number.
2. Enter message.
3. Select future time.
4. Message is automatically sent at the scheduled time.

---

## Sample Contact CSV

```csv
name,phone,course
Ali,+923001234567,Python
Sara,+923011112222,Data Science
Ahmed,+923221234567,Web Development
```

---

## Sample Template

```text
Hello {name},

Welcome to {course}.

Thank you for joining us.
```

---

## Requirements

```text
pywhatkit==5.4
selenium==4.15.2
schedule==1.2.0
pandas==2.1.3
colorama==0.4.6
phonenumbers==8.13.25
```

---

## Important Notes

* WhatsApp Web login is required before sending messages.
* Internet connection must remain active.
* Phone numbers must include country code.
* Avoid sending excessive bulk messages to prevent WhatsApp restrictions.
* Use the tool responsibly and ethically.

---

## Future Enhancements

* Media Attachment Support
* WhatsApp Group Messaging
* Excel Contact Import
* SQLite Database Integration
* Flask Web Dashboard
* User Authentication System
* Cloud Deployment
* Analytics and Reporting

---

## Educational Purpose

This project is developed for educational and learning purposes to demonstrate Python automation, file handling, scheduling, and GUI development concepts.

---

## Author

Semab Butt

MPhil Sports and Physical Education Student

---

## License

This project is intended for educational and research purposes only.
