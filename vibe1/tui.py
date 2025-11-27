import curses
import datetime
import os
import platform
import time


def _uptime_minutes() -> float:
    try:
        with open("/proc/uptime", "r", encoding="ascii") as fh:
            raw = fh.read().split()
        if not raw:
            return 0.0
        return float(raw[0]) / 60.0
    except (OSError, ValueError):
        return 0.0


def _draw(stdscr: "curses._CursesWindow") -> None:
    curses.curs_set(0)
    stdscr.nodelay(True)
    while True:
        stdscr.erase()
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = [
            "Vibe1 TUI (press q to quit)",
            f"Host: {platform.node()}",
            f"OS: {platform.system()} {platform.release()}",
            f"Python: {platform.python_version()}",
            f"Uptime: {int(_uptime_minutes())}m",
            f"Term: {os.environ.get('TERM', 'unknown')}",
            f"Time: {now}",
        ]
        for idx, text in enumerate(lines):
            stdscr.addstr(idx, 0, text)
        stdscr.refresh()
        key = stdscr.getch()
        if key in (ord("q"), 27):
            break
        time.sleep(0.1)


def main() -> None:
    curses.wrapper(_draw)


if __name__ == "__main__":
    main()
