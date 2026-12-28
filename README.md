# Desktop Locator Capture (pywinauto)

A tiny Windows tool to capture exact UI locators for desktop test automation.

**Hover over any control → press `Ctrl` → its locator is saved.**
Press `Esc` to stop.

```python
EXPLORER = {'title': 'Explorer', 'control_type': 'Button'}
SEARCH_BOX = {'auto_id': 'searchBox', 'control_type': 'Edit'}
```

## Why I built it

Inspect tools like FlaUI Inspect kept crashing on the large desktop application
I test. I needed something small and predictable: no screenshots, no pixel
matching — just the Windows **UI Automation** tree, read through
[pywinauto](https://github.com/pywinauto/pywinauto).

- **Hit testing** finds the topmost control under the mouse (`Desktop.from_point`)
- **Key polling** (`GetAsyncKeyState`) captures only on the first Ctrl press,
  so holding the key never creates duplicates
- Locators prefer `auto_id` (stable, like a roll number) and fall back to
  `title + control_type` (useful for Electron apps like VS Code)

## Usage

```bash
pip install pywinauto
python locator_capture.py
```

Captured locators are appended to `captured_locators.txt`, ready to paste into
a pywinauto test script.

## Notes

- Windows only (UI Automation).
- The editor/canvas area of many apps is one large control — buttons, tabs,
  search boxes and menus are the best capture targets.
