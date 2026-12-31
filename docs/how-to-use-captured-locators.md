# How to use captured locators in a pywinauto test

Capturing a locator is only step one. This note shows how to turn a captured
locator into a stable step in a real desktop test.

## 1. Capture the locator

Run the tool, hover over the control, and press `Ctrl`:

```bash
pip install pywinauto
python locator_capture.py
```

Press `Esc` to stop. Captured locators are appended to
`captured_locators.txt`, for example:

```python
SEARCH_BOX = {'auto_id': 'searchBox', 'control_type': 'Edit'}
EXPLORER = {'title': 'Explorer', 'control_type': 'Button'}
```

## 2. Store the locator, not the live element

Keep the dictionary in a locators module. Do not store a live element
object from a capture session — it goes stale when the app restarts or
the window is recreated. The dictionary can be reused in every run.

## 3. Use it in a test

```python
from pywinauto import Application

SEARCH_BOX = {'auto_id': 'searchBox', 'control_type': 'Edit'}

app = Application(backend="uia").connect(title_re=".*My App.*", timeout=15)
window = app.top_window()

search_box = window.child_window(**SEARCH_BOX)
search_box.wait("visible enabled ready", timeout=10)
search_box.click_input()
search_box.type_keys("invoice{ENTER}", with_spaces=True)
```

## 4. Stability checklist

- Prefer `auto_id` when it exists — it usually survives label and
  language changes better than `title`.
- Keep `control_type` in the locator. It narrows the match when two
  controls share the same title.
- Always `wait(...)` for the control before clicking or typing, instead
  of adding a fixed sleep. Desktop apps load panels at different speeds.
- If a locator matches more than one control, capture its parent panel
  first and search from that panel with `child_window(...)` instead of
  searching the whole window.
- Re-capture after a major UI update and update the dictionary in one
  place, so every test using it picks up the fix.
