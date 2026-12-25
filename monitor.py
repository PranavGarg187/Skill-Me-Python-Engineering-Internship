from collections import Counter
import os
import shutil
from datetime import datetime
BYTES_PER_GB = 1024**3
def human_size(num_bytes: int) -> str:
    """Convert raw bytes into a readable KB, MB, GB, or TB string."""
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024.0 or unit == "TB":
            return f"{size:.1f} {unit}" if unit != "B" else f"{int(size)} B"
        size /= 1024.0
def disk_usage(path: str) -> tuple[float, float, float]:
    """Return (total_gb, used_gb, free_gb) for the drive holding path."""
    usage = shutil.disk_usage(path)
    total_gb = usage.total / BYTES_PER_GB
    used_gb = usage.used / BYTES_PER_GB
    free_gb = usage.free / BYTES_PER_GB
    return total_gb, used_gb, free_gb
def folder_size(path: str) -> int:
    """Walk path and return total size in bytes, skipping inaccessible files."""
    total_bytes = 0
    for root, _, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                total_bytes += os.path.getsize(filepath)
            except (PermissionError, OSError):
                continue
    return total_bytes


def largest_files(path: str, n: int = 5) -> list[tuple[int, str]]:
    """Return the n largest files as (size_bytes, filepath) tuples, largest first."""
    entries: list[tuple[int, str]] = []
    for root, _, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            try:
                size = os.path.getsize(filepath)
            except (PermissionError, OSError):
                continue
            entries.append((size, filepath))

    entries.sort(key=lambda item: item[0], reverse=True)
    return entries[:n]
def extension_counts(path: str) -> Counter[str]:
    """Stretch goal: count files grouped by lowercase extension."""
    counts: Counter[str] = Counter()
    for root, _, files in os.walk(path):
        for name in files:
            _, ext = os.path.splitext(name)
            counts[ext.lower() if ext else "<no ext>"] += 1
    return counts
def append_log(log_path: str, line: str) -> None:
    """Append a single summary line to the log file."""
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(line + "\n")
def main() -> None:
    user_input = input("Folder to scan (press Enter for current folder): ").strip()
    target_path = user_input if user_input else os.getcwd()
    if not os.path.isdir(target_path):
        print(f"Folder not found: '{target_path}'. Please check the path and try again.")
        return
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_gb, used_gb, free_gb = disk_usage(target_path)
    free_pct = (free_gb / total_gb * 100.0) if total_gb > 0 else 0.0
    total_folder_bytes = folder_size(target_path)
    top_files = largest_files(target_path, n=5)
    ext_counts = extension_counts(target_path)
    print("\n=== System Health Report ===")
    print(f"Generated : {timestamp}")
    print(f"Target    : {os.path.abspath(target_path)}")
    print(
        f"Disk Space: {used_gb:.1f} GB used / {total_gb:.1f} GB total "
        f"({free_gb:.1f} GB free, {free_pct:.1f}% free)"
    )
    print(f"Folder    : {human_size(total_folder_bytes)}")
    print("\nTop 5 Largest Files:")
    if not top_files:
        print("  (No readable files found)")
    else:
        for idx, (size, filepath) in enumerate(top_files, start=1):
            print(f"  {idx}. {human_size(size)} — {filepath}")
    print("\nFiles by Extension (top 10):")
    if not ext_counts:
        print("  (No files found)")
    else:
        summary = ", ".join(f"{count} {ext}" for ext, count in ext_counts.most_common(10))
        print(f"  {summary}")
    log_line = (
        f"{timestamp} | free={free_pct:.1f}% | "
        f"folder={human_size(total_folder_bytes)} | path={os.path.abspath(target_path)}"
    )
    append_log("health_log.txt", log_line)
    print("\nSaved summary to health_log.txt")
if __name__ == "__main__":
    main()
