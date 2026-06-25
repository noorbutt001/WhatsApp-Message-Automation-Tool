"""Template management with dynamic variables"""

import json
import os
from config import TEMPLATES_FILE
from utils import print_success, print_error, print_info


def load_templates():
    """Load templates from file."""
    if not os.path.exists(TEMPLATES_FILE):
        # Create defaults
        default_templates = {
            "welcome": "Hello {name}, welcome to {course}! 🎉",
            "reminder": "Hi {name}, this is a reminder about your {course} class tomorrow.",
            "offer": "Hey {name}! Get 20% OFF on {course}. Limited time only!",
        }
        save_templates(default_templates)
        return default_templates

    with open(TEMPLATES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_templates(templates):
    with open(TEMPLATES_FILE, "w", encoding="utf-8") as f:
        json.dump(templates, f, indent=4, ensure_ascii=False)


def list_templates():
    templates = load_templates()
    if not templates:
        print_info("No templates available.")
        return None

    print_info("Available Templates:")
    for i, (name, content) in enumerate(templates.items(), 1):
        print(f"  {i}. {name}: {content}")
    return templates


def add_template():
    name = input("Template name: ").strip()
    if not name:
        print_error("Template name cannot be empty.")
        return
    content = input("Template content (use {name}, {course}, etc): ").strip()
    if not content:
        print_error("Template content cannot be empty.")
        return
    templates = load_templates()
    templates[name] = content
    save_templates(templates)
    print_success(f"Template '{name}' saved.")


def apply_template(template_text, variables):
    """Replace {placeholders} with variables dict."""
    try:
        return template_text.format(**variables)
    except KeyError as e:
        return template_text.replace("{" + str(e).strip("'") + "}", "")