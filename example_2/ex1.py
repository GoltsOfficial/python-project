import subprocess
import os
import sys


def get_summary_rss():
    file_path = "output_file.txt"
    result = subprocess.check_output(["ps", "aux"], text=True)

    if not os.path.exists(file_path):
        open(file_path, "w").close()

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(result)

    total_rss_kb = 0
    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()
        headers = lines[0].split()
        rss_index = headers.index("RSS")
        for line in lines[1:]:
            cols = line.split()
            if len(cols) > rss_index and cols[rss_index].isdigit():
                total_rss_kb += int(cols[rss_index])

    total_rss_mb = total_rss_kb / 1024
    total_rss_gb = total_rss_mb / 1024
    print(f"Sum RSS: {total_rss_kb} KB - {total_rss_mb:.2f} MB - {total_rss_gb:.2f} GB")


if __name__ == "__main__":
    get_summary_rss()
