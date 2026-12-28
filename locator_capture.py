"""Desktop locator capture for pywinauto.

Hover over any Windows UI control and press Ctrl to save its locator
(auto_id / title / control_type) to captured_locators.txt.
Press Esc to stop.

Why: heavyweight inspect tools can crash on large desktop apps. This is a
small, predictable alternative that reads the Windows UI Automation tree
directly through pywinauto - no screenshots, no pixels.

Usage:
    pip install pywinauto
    python locator_capture.py
"""

import ctypes
import time
from ctypes import wintypes
from pathlib import Path

from pywinauto import Desktop

VK_CONTROL = 0x11
VK_ESCAPE = 0x1B

OUTPUT = Path("captured_locators.txt")

user32 = ctypes.windll.user32
desktop = Desktop(backend="uia")


def key_down(vk: int) -> bool:
    return bool(user32.GetAsyncKeyState(vk) & 0x8000)


def make_name(title: str, auto_id: str) -> str:
    raw = auto_id or title or "ELEMENT"
    name = "".join(ch if ch.isalnum() else "_" for ch in raw).strip("_").upper()
    return name or "ELEMENT"


def capture() -> None:
    point = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(point))
    element = desktop.from_point(point.x, point.y)
    info = element.element_info

    auto_id = (info.automation_id or "").strip()
    title = (info.name or "").strip()
    control_type = (info.control_type or "").strip()

    locator = {}
    if auto_id:
        locator["auto_id"] = auto_id
    if title:
        locator["title"] = title
    if control_type:
        locator["control_type"] = control_type

    line = f"{make_name(title, auto_id)} = {locator}"
    existing = OUTPUT.read_text(encoding="utf-8").splitlines() if OUTPUT.exists() else []
    if line in existing:
        print("Already saved:", line)
        return
    with OUTPUT.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print("Saved:", line)


def main() -> None:
    print("Hover a control and press Ctrl to capture. Esc to stop.")
    was_down = False
    while True:
        if key_down(VK_ESCAPE):
            print("Stopped.")
            break
        down = key_down(VK_CONTROL)
        if down and not was_down:
            try:
                capture()
            except Exception as exc:  # one unreadable control should not crash the tool
                print("Could not capture:", exc)
        was_down = down
        time.sleep(0.05)  # poll ~20x per second


if __name__ == "__main__":
    main()
