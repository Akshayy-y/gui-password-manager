import tkinter as tk
from tkinter import messagebox
from cryptography.fernet import Fernet
import os
import json
import random
import string

# --- Encryption Key Handling ---
def generate_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    return open("key.key", "rb").read()

if not os.path.exists("key.key"):
    generate_key()

fernet = Fernet(load_key())

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

# --- Save password function ---
def save_password():
    website = website_entry.get().strip()
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    if not website or not username or not password:
        messagebox.showwarning("Warning", "Please fill out all fields.")
        return

    encrypted_password = fernet.encrypt(password.encode()).decode()

    new_data = {
        website: {
            "username": username,
            "password": encrypted_password
        }
    }

    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
        else:
            data = {}
    except json.JSONDecodeError:
        data = {}

    data.update(new_data)

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

    website_entry.delete(0, tk.END)
    username_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

    messagebox.showinfo("Success", "Encrypted password saved!")

# --- Search password function ---
def search_password():
    website = website_entry.get().strip()
    if not website:
        messagebox.showwarning("Warning", "Enter a website name to search.")
        return

    if not os.path.exists(DATA_FILE):
        messagebox.showerror("Error", "No data file found.")
        return

    with open(DATA_FILE, "r") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            messagebox.showerror("Error", "Data file is corrupted.")
            return

    if website in data:
        username = data[website]["username"]
        try:
            decrypted_password = fernet.decrypt(data[website]["password"].encode()).decode()
            messagebox.showinfo(
                f"Details for {website}",
                f"Username: {username}\nPassword: {decrypted_password}"
            )
        except Exception as e:
            messagebox.showerror("Error", f"Failed to decrypt password: {e}")
    else:
        messagebox.showinfo("Not Found", f"No entry found for '{website}'.")

# --- Generate password function ---
def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choices(characters, k=12))
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

# --- UI Setup ---
window = tk.Tk()
window.title("Password Manager")
window.config(padx=40, pady=40)

# Labels
tk.Label(text="Website:").grid(row=0, column=0)
tk.Label(text="Email/Username:").grid(row=1, column=0)
tk.Label(text="Password:").grid(row=2, column=0)

# Entries
website_entry = tk.Entry(width=21)
website_entry.grid(row=0, column=1)
website_entry.focus()

username_entry = tk.Entry(width=35)
username_entry.grid(row=1, column=1, columnspan=2)

password_entry = tk.Entry(width=21)
password_entry.grid(row=2, column=1)

# Buttons
search_button = tk.Button(text="Search", command=search_password)
search_button.grid(row=0, column=2)

generate_button = tk.Button(text="Generate", command=generate_password)
generate_button.grid(row=2, column=2)

add_button = tk.Button(text="Add", width=36, command=save_password)
add_button.grid(row=3, column=1, columnspan=2)

import shutil
from datetime import datetime

def on_closing():
    try:
        if os.path.exists(DATA_FILE):
            # Make backup folder if it doesn't exist
            backup_folder = os.path.join(os.path.dirname(__file__), "backups")
            os.makedirs(backup_folder, exist_ok=True)

            # Format: backup_2025-08-02_14-32.json
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
            backup_file = os.path.join(backup_folder, f"backup_{timestamp}.json")

            shutil.copy2(DATA_FILE, backup_file)

    except Exception as e:
        print("Backup failed:", e)
    window.destroy()

window.protocol("WM_DELETE_WINDOW", on_closing)
window.mainloop()


window.mainloop()
