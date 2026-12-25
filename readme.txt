Computer Health Report Monitor (monitor.py)

A lightweight Python script built using only the standard library (os, shutil, datetime, collections) that generates a quick health report of your computer—covering disk space, folder sizes, largest files, and file extension counts—and logs a one-line summary after every run.

✨ Features

Disk Usage Overview: Displays total, used, and free disk space in GB along with the free-space percentage.

Folder Size Calculation: Recursively calculates the total size of any target folder.

Top 5 Largest Files: Lists the 5 biggest files inside the scanned folder from largest to smallest.

Human-Readable Sizes: Automatically converts raw bytes into clean B, KB, MB, GB, and TB formats.

Persistent Logging: Appends a timestamped one-line summary to health_log.txt on every run without overwriting previous logs.

Safe Error Handling: Gracefully handles non-existent folders and skips restricted/system files that raise PermissionError or OSError.

Stretch Goal Included: Counts and displays the top file extensions in the scanned directory.

📋 Requirements

Python 3.9+

No external packages required (uses only built-in Python standard library modules).

🚀 How to Run

Open your terminal or PowerShell in the project folder.

Run the script:

python monitor.py


When prompted:

Enter a folder path to scan (e.g., C:\Users\YourName\Downloads or ~/Downloads), or

Press Enter to scan the current working directory.

📄 Example Output

Folder to scan (press Enter for current folder):

=== System Health Report ===
Generated : 2026-12-25 17:18:00
Target    : C:\Users\You\Projects\health-monitor
Disk Space: 210.5 GB used / 475.0 GB total (264.5 GB free, 55.7% free)
Folder    : 12.4 MB

Top 5 Largest Files:
  1. 5.0 MB — C:\Users\You\Projects\health-monitor\sample_video.mp4
  2. 3.2 MB — C:\Users\You\Projects\health-monitor\archive.zip
  3. 1.8 MB — C:\Users\You\Projects\health-monitor\report.pdf
  4. 950.4 KB — C:\Users\You\Projects\health-monitor\data.csv
  5. 412.0 KB — C:\Users\You\Projects\health-monitor\image.png

Files by Extension (top 10):
  12 .pdf, 8 .png, 5 .py, 2 .txt

Saved summary to health_log.txt


Log File (health_log.txt)

Each execution appends a single line in the following format:

2026-12-25 17:18:00 | free=55.7% | folder=12.4 MB | path=C:\Users\You\Projects\health-monitor


📁 Project Structure

.
├── monitor.py       # Main health report script
├── health_log.txt   # Auto-generated log file (created on first run)
└── README.md        # Project documentation
