"""Optional Tkinter GUI for WhatsApp Automation"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from message_sender import send_message_now
from logger import view_logs


class WhatsAppGUI:
    def __init__(self, root):
        self.root = root
        root.title("WhatsApp Automation Tool")
        root.geometry("500x450")
        root.configure(bg="#075E54")

        tk.Label(root, text="WhatsApp Automation", bg="#075E54",
                 fg="white", font=("Arial", 18, "bold")).pack(pady=10)

        frame = tk.Frame(root, bg="#ECE5DD", padx=20, pady=20)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        tk.Label(frame, text="Phone (+countrycode):", bg="#ECE5DD",
                 font=("Arial", 11)).pack(anchor="w")
        self.phone_entry = tk.Entry(frame, font=("Arial", 11), width=40)
        self.phone_entry.pack(pady=5, fill="x")

        tk.Label(frame, text="Message:", bg="#ECE5DD",
                 font=("Arial", 11)).pack(anchor="w")
        self.msg_text = scrolledtext.ScrolledText(frame, height=8, font=("Arial", 10))
        self.msg_text.pack(pady=5, fill="both", expand=True)

        btn_frame = tk.Frame(frame, bg="#ECE5DD")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="📤 Send", command=self.send_msg,
                  bg="#25D366", fg="white", font=("Arial", 11, "bold"),
                  padx=20).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="📋 View Logs", command=self.show_logs,
                  bg="#128C7E", fg="white", font=("Arial", 11, "bold"),
                  padx=20).grid(row=0, column=1, padx=5)

    def send_msg(self):
        phone = self.phone_entry.get().strip()
        message = self.msg_text.get("1.0", tk.END).strip()
        if not phone or not message:
            messagebox.showerror("Error", "Phone and message required.")
            return
        if messagebox.askyesno("Preview", f"Send to {phone}?\n\n{message}"):
            ok = send_message_now(phone, message)
            if ok:
                messagebox.showinfo("Success", "Message sent!")
            else:
                messagebox.showerror("Failed", "Could not send. Check logs.")

    def show_logs(self):
        view_logs()
        messagebox.showinfo("Logs", "Check terminal for full log view.")


if __name__ == "__main__":
    root = tk.Tk()
    WhatsAppGUI(root)
    root.mainloop()