"""Entry point for the CBR/CBZ converter application."""

import sys
from gui import ConverterGUI


def main():
    # Create the GUI and start the mainloop
    app = ConverterGUI()
    app.mainloop()


if __name__ == "__main__":
    # Ensure a consistent entry point for PyInstaller
    sys.argv[0] = "cbr2cbz.exe"
    main()
