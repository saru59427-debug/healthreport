# PySentinel - Automated Web Intelligence & System Monitor

## Project Description
PySentinel is a beginner-friendly Python application that monitors basic computer health by checking disk space, folder sizes, and the largest files. It displays a clean system health report in the terminal and saves the results to a log file for history tracking.

## Project Objectives
- Create a Python application using only standard library modules
- Monitor disk space usage (total, used, free, and free percentage)
- Calculate folder sizes using `os.walk()`
- Find and display the top largest files in a selected folder
- Present a professional-formatted system health report in the terminal
- Save monitoring results to a log file with append-only mode (preserving history)
- Handle invalid folder paths and permission errors gracefully

## Technologies Used
- Python 3
- Standard library modules: `os`, `shutil`, `datetime`
- No external dependencies required

## Main Features
- Display the application name "PySentinel"
- Show current date and time
- Ask user to enter a folder path (default to current folder if Enter is pressed)
- Display disk information (total, used, free space and free percentage)
- Display selected folder size
- Display the top 5 largest files with names and sizes
- Show a neatly formatted system health report
- Save summary to `health_log.txt`
- Append new results every time the application runs
- Never delete previous log entries
- Handle invalid folder paths without crashing
- Handle `PermissionError` when accessing restricted files

## Project Folder Structure
```
PySentinel/
│
├── monitor.py       # Main Python script containing all monitoring functions
├── health_log.txt   # Log file that accumulates health reports (created automatically)
└── README.md        # This file - project documentation
```

## How to Run the Application

### Prerequisites
- Python 3 installed on your system
- No external packages needed (uses only standard library)

### Execution Steps
1. Navigate to the PySentinel folder:
   ```bash
   cd path/to/PySentinel
   ```

2. Run the application:
   ```bash
   python monitor.py
   ```

3. Enter a folder path when prompted, or press Enter to scan the current folder

4. View the system health report displayed in the terminal

5. Check `health_log.txt` to see the history of previous runs

## Sample Terminal Output

```
========================================
          PYSENTINEL MONITOR
       SYSTEM HEALTH SNAPSHOT
========================================

Date & Time: 2026-12-27 01:24:00

DISK INFORMATION
----------------------------------------
Total Space : 250.00 GB
Used Space  : 120.50 GB
Free Space  : 129.50 GB
Free Space %: 51.80 %

FOLDER INFORMATION
----------------------------------------
Scanned Folder : C:\Users\saru5\OneDrive\Desktop\health report
Total Size     : 15.23 MB

TOP 5 LARGEST FILES
----------------------------------------
1. file1.txt – 2.45 MB
2. file2.doc – 1.20 MB
3. image.png – 850.00 KB
4. data.csv – 600.50 KB
5. notes.txt – 200.75 KB

========================================
       HEALTH REPORT COMPLETED
========================================

Log saved successfully!
```

## Log File History
Each time the application runs, a new entry is appended to `health_log.txt`. The log file preserves all previous reports, allowing you to track system health over time. The log format mirrors the terminal output, making it easy to review historical data.

**Example health_log.txt content:**
```
========================================
          PYSENTINEL MONITOR
       SYSTEM HEALTH SNAPSHOT
========================================

Date & Time: 2026-12-27 01:24:00

DISK INFORMATION
----------------------------------------
Total Space : 250.00 GB
Used Space  : 120.50 GB
Free Space  : 129.50 GB
Free Space %: 51.80 %

FOLDER INFORMATION
----------------------------------------
Scanned Folder : C:\Users\saru5\OneDrive\Desktop\health report
Total Size     : 15.23 MB

TOP 5 LARGEST FILES
----------------------------------------
1. file1.txt – 2.45 MB
2. file2.doc – 1.20 MB
3. image.png – 850.00 KB
4. data.csv – 600.50 KB
5. notes.txt – 200.75 KB

========================================
       HEALTH REPORT COMPLETED
========================================
---

========================================
          PYSENTINEL MONITOR
       SYSTEM HEALTH SNAPSHOT
========================================

Date & Time: 2026-12-27 02:15:30

DISK INFORMATION
----------------------------------------
Total Space : 250.00 GB
Used Space  : 119.80 GB
Free Space  : 130.20 GB
Free Space %: 52.08 %

FOLDER INFORMATION
----------------------------------------
Scanned Folder : C:\Users\saru5\OneDrive\Desktop\health report
Total Size     : 14.90 MB

TOP 5 LARGEST FILES
----------------------------------------
1. file1.txt – 2.50 MB
2. file2.doc – 1.15 MB
3. image.png – 800.00 KB
4. data.csv – 550.25 KB
5. notes.txt – 180.40 KB

========================================
       HEALTH REPORT COMPLETED
========================================
---
```