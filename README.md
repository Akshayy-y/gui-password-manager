# 🔐 GUI Password Manager

A beginner-friendly Python project to securely store and manage passwords locally using a graphical interface and encryption.

## ✨ Features

- 🔑 Save website, email/username, and password entries
- 🧠 Encrypted password storage using `cryptography` (Fernet)
- 🔎 Search saved entries by website
- 🔐 Hide/show password option (optional)
- 🔄 Auto-backup of data on exit
- 🧰 Built with `Tkinter` GUI

---

## 🛠️ Tech Stack

- Python 3.x
- Tkinter (GUI)
- `cryptography` library for encryption
- JSON for data storage

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/gui-password-manager.git
cd gui-password-manager

pip install cryptography
python main.py

💡 Future Ideas
Add a "Show All Saved Entries" window

Add a "Change Master Key" feature

Export to CSV (optionally decrypted)

Add password strength checker

