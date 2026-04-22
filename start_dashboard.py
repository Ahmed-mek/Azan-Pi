from __future__ import annotations

import os
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
HTML_PATH = BASE_DIR / "prayer_dashboard.html"
LOG_PATH = BASE_DIR / "attendance.txt"


def main() -> None:
    os.environ.setdefault("DISPLAY", ":0")

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_PATH, "a", encoding="utf-8") as log_file:
        log_file.write(f"{timestamp}\n")

    try:
        import webview  # type: ignore
    except Exception:
        print(
            "Missing dependency: pywebview.\n"
            "On Raspberry Pi (Debian/Raspberry Pi OS), install:\n"
            "  sudo apt install python3-webview gir1.2-webkit2-4.0\n"
            "Then re-run:\n"
            "  DISPLAY=:0 python3 start_dashboard.py",
            file=sys.stderr,
        )
        raise SystemExit(1)

    webview.create_window(
        "Prayer Dashboard",
        str(HTML_PATH),
        fullscreen=True,
        frameless=True,
    )
    webview.start()


if __name__ == "__main__":
    main()
