# CBR/CBZ Converter

This small Python application converts comic archive files between the **CBR** (RAR) and **CBZ** (ZIP) formats.  The GUI is built with `tkinter`, so it runs on Windows, macOS and Linux without extra dependencies.

## Features
* Batch conversion – select individual files or an entire folder.
* Choose direction: **CBR → CBZ** or **CBZ → CBR**.
* Optional deletion of the original file after a successful conversion.
* Simple, one‑file executable created with `PyInstaller`.

## Requirements
* Python 3.9+ (any interpreter that ships `tkinter`).
* `pip install -r requirements.txt`

## Running the GUI locally
```bash
python -m pip install -r requirements.txt
python cbr2cbz/main.py
```

## Building a One‑File Executable
```powershell
pyinstaller --onefile --add-data "cbr2cbz;." --noconsole cbr2cbz/main.py
```
The resulting `dist/cbr2cbz.exe` (or `cbr2cbz` on macOS/Linux) can be moved anywhere and run without needing Python.

## File Structure
```
cbr2cbz/
├── converter.py          # Core conversion logic
├── gui.py                # Tkinter UI
├── main.py               # Entry point
├── requirements.txt
└── README.md
```
Happy converting! 🎉
