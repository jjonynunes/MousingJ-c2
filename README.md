<h1 align="center">🐭 MOUSINGJ C2 Framework 🐭</h1>

```markdown
**MOUSINGJ** is an advanced, asynchronous Command and Control (C2) framework built with Python, Flask, and modern web technologies. It features a fully interactive web-based terminal, end-to-end encrypted communications, and a wide array of post-exploitation modules for both Windows and Unix-like environments.

> ⚠️ **Disclaimer:** This tool is designed strictly for educational purposes, authorized red teaming, and penetration testing. The author(s) are not responsible for any misuse or illegal activities conducted with this software.

---

## 🚀 Features
* **Asynchronous Web Dashboard:** Real-time UI updates without page reloads using background API polling.
* **Interactive Terminal:** A sleek, fully functional web console that supports native Windows formatting, multi-line outputs, and live command tracking.
* **Hybrid Cryptography:** Secure payload delivery and task execution using RSA for initial key exchange and AES (Fernet) for all subsequent communications.
* **Post-Exploitation Modules:** In-memory AMSI patching, Process Injection (Shellcode), live webcam streaming, stealth keystroke logging, and advanced persistence (Registry, Cron, Systemd, etc.).

---

## ⚙️ Step-by-Step Setup Guide

Follow these steps exactly to get the C2 server and your first agent running.

### Step 1: Install Dependencies
You need Python 3.8+ installed. You must install the required Python libraries for both the server and the target machine.

**On the Server / Attacker Machine:**
```bash
pip install Flask Flask-SQLAlchemy cryptography

```

**On the Target / Victim Machine:**

```bash
pip install requests cryptography opencv-python Pillow pynput

```

### Step 2: Generate Cryptographic Keys

Because this framework uses end-to-end encryption, you must generate the master keys before starting the server. Run the key generator script on your server machine:

```bash
python keygen.py

```

*This will generate two files: `SERVER_PRIVATE_KEY.txt` and `AGENT_PUBLIC_KEY.txt`.*

### Step 3: Start the C2 Server

Start the Flask server. On its first run, it will automatically build the SQLite database (`c2_database.db`) to track your agents and tasks.

```bash
python app.py

```

Once it is running, open your web browser and navigate to: **`https://127.0.0.1:5000`** (or your server's IP address).

### Step 4: Deploy the Agent

To connect a target machine to your server:

1. Copy `agent.py` and `AGENT_PUBLIC_KEY.txt` to the target machine. Ensure they are in the same folder.
2. Open `agent.py` and ensure the `c2_url` variable points to your server's IP address.
3. Run the agent:

```bash
python agent.py

```

The agent will securely check in, trade session keys, and instantly appear in your web dashboard!

---

## 💻 Available Commands

You can use the UI buttons on the web dashboard or type commands directly into the terminal interface.

| Command | Description |
| --- | --- |
| `whoami`, `dir`, `ipconfig` | Executes standard OS commands natively. |
| `__amsi_patch__` | Injects an AMSI bypass into the current process. |
| `__inject__ <PID> <SHELLCODE>` | Injects hexadecimal shellcode into the target process. |
| `__screenshot__` | Captures the target's primary display. |
| `__webcam__` | Captures a single frame from the primary webcam. |
| `__stream_start__` / `__stream_stop__` | Starts or stops a live webcam feed. |
| `__keylog_start__` | Silently starts recording keystrokes. |
| `__keylog_dump__` | Prints all recorded keystrokes to the terminal. |
| `__set_sleep <SECONDS>` | Updates the agent's beacon interval. |
| `__upload__ <FILE>::<DEST>` | Uploads a staged file to the agent. |
| `__download__ <PATH>` | Downloads a specific file from the agent to the server. |

---

## 🔒 Security Notice for Developers

If you are forking or modifying this framework, **never commit your database or private keys to a public repository**. Ensure your `.gitignore` is properly configured to ignore `SERVER_PRIVATE_KEY.txt`, `c2_database.db`, and your `loot/` folders.

```

### The "Preview" Trick
Before you hit the green **Commit changes** button, click the **Preview** tab (right next to the **Edit** tab on your screen). 

If you pasted it correctly, you will instantly see the nice grey code boxes appear. Once it looks perfect in the Preview, hit Commit!

```
