import argparse
import json
import subprocess
import sys
from typing import Any, Dict


def emit_status(label: str, tooltip: str) -> None:
    payload = {"text": label, "tooltip": tooltip, "class": "vibe1"}
    sys.stdout.write(json.dumps(payload) + "\n")
    sys.stdout.flush()


def parse_click_event(raw: str) -> Dict[str, Any]:
    try:
        return json.loads(raw.strip() or "{}")
    except json.JSONDecodeError:
        return {}


def launch_tui(terminal_cmd: str) -> None:
    command = f"{terminal_cmd} vibe1-tui"
    try:
        subprocess.Popen(command, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except OSError:
        # If the terminal command is invalid, surface a tooltip update to hint.
        emit_status("TUI", "Failed to launch terminal; check --terminal")


def run(label: str, tooltip: str, terminal_cmd: str) -> None:
    emit_status(label, tooltip)
    for raw in sys.stdin:
        event = parse_click_event(raw)
        if not event:
            continue
        if event.get("button"):
            launch_tui(terminal_cmd)
            emit_status(label, tooltip)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Waybar custom module for Vibe1 TUI")
    parser.add_argument("--label", default="TUI", help="Text shown in Waybar (default: TUI)")
    parser.add_argument("--tooltip", default="Open Vibe1 TUI", help="Tooltip text")
    parser.add_argument(
        "--terminal",
        default="alacritty -e",
        help="Terminal command used to spawn the TUI (include -e/--command flag as needed)",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    run(args.label, args.tooltip, args.terminal)


if __name__ == "__main__":
    main()
