#!/usr/bin/env python3
"""PySentinel - Automated Web Intelligence & System Monitor

A beginner-friendly Python application that monitors basic computer health
by checking disk space, folder sizes, and the largest files.
"""

import os
import shutil
from datetime import datetime


def human_size(num_bytes):
    """Convert bytes into KB, MB, and GB for readable file sizes."""
    if num_bytes >= 1073741824:  # 1 GB = 2^30
        return f"{num_bytes / 1073741824:.2f} GB"
    elif num_bytes >= 1048576:  # 1 MB = 2^20
        return f"{num_bytes / 1048576:.2f} MB"
    elif num_bytes >= 1024:  # 1 KB = 2^10
        return f"{num_bytes / 1024:.2f} KB"
    else:
        return f"{num_bytes} bytes"


def disk_usage(path):
    """Get disk space information for the given path.
    
    Returns total, used, free space in bytes and free percentage.
    """
    total, used, free = shutil.disk_usage(path)
    free_percent = (free / total) * 100 if total > 0 else 0
    return total, used, free, free_percent


def folder_size(path):
    """Calculate the total size of a folder using os.walk().
    
    Handles permission errors gracefully.
    Returns total size in bytes.
    """
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    total_size += os.path.getsize(filepath)
                except (PermissionError, OSError):
                    # Skip files we can't access
                    pass
    except (PermissionError, OSError):
        # Skip directories we can't access
        pass
    return total_size


def largest_files(path, n=5):
    """Find the largest files in the selected folder.
    
    Returns a list of (filename, size_in_bytes) tuples, sorted by size descending.
    """
    files = []
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    size = os.path.getsize(filepath)
                    files.append((filepath, size))
                except (PermissionError, OSError):
                    # Skip files we can't access
                    pass
    except (PermissionError, OSError):
        pass
    
    # Sort by size descending and return top n
    files.sort(key=lambda x: x[1], reverse=True)
    return files[:n]


def get_folder_path():
    """Ask the user to enter a folder path.
    
    If the user presses Enter, scan the current folder.
    Returns the folder path string.
    """
    path = input("Enter folder path (press Enter for current folder): ").strip()
    if not path:
        path = os.getcwd()
    return path


def format_size(num_bytes):
    """Format size in bytes to MB string."""
    return human_size(num_bytes)


def main():
    """Main function to run the PySentinel health monitor."""
    print("=" * 42)
    print("          PYSENTINEL MONITOR")
    print("       SYSTEM HEALTH SNAPSHOT")
    print("=" * 42)
    
    # Current date and time
    now = datetime.now()
    date_time = now.strftime("%Y-%m-%d %H:%M:%S")
    print(f"\nDate & Time: {date_time}")
    
    # Disk information
    print("\nDISK INFORMATION")
    print("-" * 34)
    total, used, free, free_percent = disk_usage(os.getcwd())
    print(f"Total Space: {human_size(total)}")
    print(f"Used Space:  {human_size(used)}")
    print(f"Free Space:  {human_size(free)}")
    print(f"Free Space %: {free_percent:.2f}%")
    
    # Get folder path from user
    folder_path = get_folder_path()
    
    # Ensure path exists
    if not os.path.exists(folder_path):
        print(f"\nWarning: Folder '{folder_path}' does not exist. Using current folder.")
        folder_path = os.getcwd()
    
    # Folder information
    print("\nFOLDER INFORMATION")
    print("-" * 34)
    scanned_size = folder_size(folder_path)
    print(f"Scanned Folder: {folder_path}")
    print(f"Total Size:     {format_size(scanned_size)}")
    
    # Top 5 largest files
    print("\nTOP 5 LARGEST FILES")
    print("-" * 34)
    largest = largest_files(folder_path, 5)
    if largest:
        for i, (filepath, size) in enumerate(largest, 1):
            # Get just the filename from the full path
            filename = os.path.basename(filepath)
            print(f"{i}. {filename} – {format_size(size)}")
    else:
        print("No files found or unable to scan folder.")
    
    # Completed message
    print("\n" + "=" * 42)
    print("       HEALTH REPORT COMPLETED")
    print("=" * 42)
    
    # Save to log file
    log_entry = format_report(date_time, total, used, free, free_percent,
                              folder_path, scanned_size, largest)
    save_log(log_entry)
    
    print("\nLog saved successfully!")


def format_report(date_time, total, used, free, free_percent,
                  folder_path, scanned_size, largest):
    """Format the health report as a string for logging."""
    lines = []
    lines.append("=" * 42)
    lines.append("          PYSENTINEL MONITOR")
    lines.append("       SYSTEM HEALTH SNAPSHOT")
    lines.append("=" * 42)
    lines.append("")
    lines.append(f"Date & Time: {date_time}")
    lines.append("")
    lines.append("DISK INFORMATION")
    lines.append("-" * 34)
    lines.append(f"Total Space: {human_size(total)}")
    lines.append(f"Used Space:  {human_size(used)}")
    lines.append(f"Free Space:  {human_size(free)}")
    lines.append(f"Free Space %: {free_percent:.2f}%")
    lines.append("")
    lines.append("FOLDER INFORMATION")
    lines.append("-" * 34)
    lines.append(f"Scanned Folder: {folder_path}")
    lines.append(f"Total Size:     {format_size(scanned_size)}")
    lines.append("")
    lines.append("TOP 5 LARGEST FILES")
    lines.append("-" * 34)
    if largest:
        for i, (filepath, size) in enumerate(largest, 1):
            filename = os.path.basename(filepath)
            lines.append(f"{i}. {filename} – {format_size(size)}")
    else:
        lines.append("No files found or unable to scan folder.")
    lines.append("")
    lines.append("=" * 42)
    lines.append("       HEALTH REPORT COMPLETED")
    lines.append("=" * 42)
    lines.append("")
    return "\n".join(lines)


def save_log(log_entry):
    """Append the log entry to health_log.txt.
    
    Creates the file if it doesn't exist.
    Appends new results every time, never deleting previous entries.
    """
    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "health_log.txt")
    try:
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(log_entry + "\n---\n")
    except (PermissionError, OSError) as e:
        print(f"\nWarning: Could not save log file: {e}")


if __name__ == "__main__":
    main()