# Vibe1 TUI + Waybar module

Lightweight Python helper for an Omarchy setup: a Waybar custom module that shows an icon and launches a TUI when clicked.

## Features
- Persistent Waybar script that renders an icon and tooltip.
- Handles Waybar click events and spawns a terminal running the TUI.
- Minimal curses TUI with system info; press `q` to quit.

## Install
Use your local interpreter (no external deps):
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Run the TUI directly
```bash
vibe1-tui
```

## Weather module
A small helper that fetches current conditions and a forecast from Open-Meteo, intended for a Waybar custom module tooltip.

```bash
python vibe1/weather.py
```

### Location and options
- Auto-detects location via IP; override with `WEATHER_LAT`, `WEATHER_LON`, and optional `WEATHER_CITY`.
- Honors `WEATHER_LAT`/`WEATHER_LON` even if invalid values are provided (it falls back to IP lookup).
- Output is JSON with Pango markup for a Waybar tooltip and text for the bar itself.

## Waybar integration
Add a custom module to your Waybar config:
```json
{
  "custom/vibe1": {
    "return-type": "json",
    "interval": 0,
    "exec": "vibe1-waybar --terminal \"ghostty\"",
    "on-click": "true",
    "tail": true
  }
}
```

Include `custom/vibe1` in your Waybar `modules-right` or `modules-left` list. The `on-click` flag in Waybar ensures click events are forwarded to the script (no separate shell command needed).

### Terminal command
By default `--terminal` is `ghostty`. Override if you use another emulator:
```bash
vibe1-waybar --terminal \"kitty\"
```

### Notes
- The script listens for click payloads on stdin. Waybar must run it with `tail: true`.
- If your terminal command requires arguments, quote the full command: `--terminal \"kitty --class Vibe1\"`.
- The TUI is minimal; extend `vibe1/tui.py` with the details you want to display.
