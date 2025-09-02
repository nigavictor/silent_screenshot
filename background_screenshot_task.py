#!/usr/bin/env python3
import time, os
from pathlib import Path
from dotenv import load_dotenv
from screenshot_utils import take_screenshot

load_dotenv()

INTERVAL_SEC = int(os.getenv("INTERVAL_SEC", 10))

def main():
    # The SNAPS_DIR is now managed by screenshot_utils.py
    while True:
        take_screenshot()       # full-screen screenshot
        time.sleep(INTERVAL_SEC)

if __name__ == "__main__":
    os.environ["PYTHONUNBUFFERED"] = "1"
    main()
