Simple Cloud Allocator (Tkinter GUI)

A lightweight, interactive desktop application built with Python + Tkinter that simulates basic cloud-resource allocation.
You can define total cloud capacity (CPU, RAM, Storage), enter the number of users, input each user’s resource request, and the app will automatically approve/reject based on availability — updating remaining resources in real time.

✨ Features

Clean Dark-Themed UI using Tkinter

Interactive dialogs for per-user CPU/RAM/Storage requests

Automatic allocation engine

Approves requests if resources are available

Rejects if not enough CPU, RAM, or storage

Live summary output showing:

Each user’s approval/rejection result

Remaining cloud capacity after allocation

Fullscreen launch + Escape-to-close shortcut

Fully self-contained — no external dependencies

📸 Interface Overview

Dark navy main window

Input section for cloud capacity

"Allocate" button

Scrollable result output

Pop-up dialogs to collect user requests

🚀 Getting Started
Prerequisites

Python 3.8+

Tkinter (included with most Python installations)

Run the App
python your_script_name.py

📂 Project Structure
/cloud-resource-allocator-gui
 └── main.py        # The Tkinter application

🧠 How It Works

Enter:

Total CPU cores

Total RAM (GB)

Total Storage (GB)

Number of users

For each user, a dialog pops up asking for:

CPU needed

RAM needed

Storage needed

The allocator compares each request with the current remaining resources:

Approved → resources deducted

Rejected → no change

Results appear in a styled output panel with remaining cloud capacity.

🛠 Customization

You can easily tweak:

Default cloud capacity

UI colors

Fonts

Allocation logic (e.g., priority queues, fairness rules)

📜 License

This project is free to use and modify. Add any license you prefer (MIT recommended).
