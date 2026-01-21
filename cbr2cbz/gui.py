"""Tkinter GUI for the CBR/CBZ converter.

Features
--------
* Select one or many files (.cbr or .cbz) or a folder.
* Choose conversion direction (CBR→CBZ or CBZ→CBR).
* Optional: delete source after conversion.
* Progress status shown in a simple text widget.
"""

import os
import threading
from pathlib import Path
from tkinter import Tk, Button, Label, Checkbutton, Radiobutton, IntVar, StringVar, Listbox, END, filedialog, messagebox
from tkinter import ttk

from converter import convert_cbr_to_cbz, convert_cbz_to_cbr


class ConverterGUI(Tk):
    def __init__(self):
        super().__init__()
        self.title("CBR/CBZ Converter")
        self.geometry("500x400")

        # Variables
        self.paths = []
        self.delete_var = IntVar(value=0)
        self.direction = StringVar(value="cbr2cbz")  # or "cbz2cbr"

        # Widgets
        Label(self, text="Select CBR/CBZ files or folder:").pack(pady=5)
        Button(self, text="Add Files", command=self.add_files).pack(pady=2)
        Button(self, text="Add Folder", command=self.add_folder).pack(pady=2)

        self.listbox = ttk.Treeview(self, columns=("fullpath",), show="tree")
        self.listbox.pack(pady=5, fill="both", expand=True)
        self.update_listbox()

        Label(self, text="Conversion direction:").pack(pady=5)
        Radiobutton(self, text="CBR → CBZ", variable=self.direction, value="cbr2cbz").pack(anchor='w')
        Radiobutton(self, text="CBZ → CBR", variable=self.direction, value="cbz2cbr").pack(anchor='w')

        Checkbutton(self, text="Delete originals after conversion", variable=self.delete_var).pack(pady=5)

        convert_btn = ttk.Button(self, text="Convert", command=self.start_conversion)
        convert_btn.pack(pady=10)

        self.status = ttk.Label(self, text="", anchor='w')
        self.status.pack(fill='x', padx=5, pady=5)
        # Progress bar
        self.progress = ttk.Progressbar(self, orient='horizontal', mode='determinate')
        self.progress.pack(fill='x', padx=5, pady=5)

    def add_files(self):
        files = filedialog.askopenfilenames(title="Select files", filetypes=[("CBR/CBZ", ".cbr .cbz")])
        if files:
            self.paths.extend(files)
            self.update_listbox()

    def add_folder(self):
        folder = filedialog.askdirectory(title="Select folder")
        if folder:
        for root, _, files in os.walk(folder):
            for f in files:
                if f.lower().endswith((".cbr", ".cbz")):
                    self.paths.append(os.path.join(root, f))
            self.update_listbox()

    def update_listbox(self):
        self.listbox.delete(0, END)
        for p in self.paths:
            self.listbox.insert(END, p)

    def start_conversion(self):
        if not self.paths:
            messagebox.showwarning("No files", "Please add files or a folder first.")
            return
        # Run conversion in a thread to keep UI responsive
        threading.Thread(target=self.convert_worker, daemon=True).start()

    def convert_worker(self):
        total = len(self.paths)
        for idx, path in enumerate(self.paths, 1):
            try:
                if self.direction.get() == "cbr2cbz":
                    new_path = convert_cbr_to_cbz(path, delete_original=bool(self.delete_var.get()))
                else:
                    new_path = convert_cbz_to_cbr(path, delete_original=bool(self.delete_var.get()))
                msg = f"{idx}/{total}: Converted {Path(path).name} → {Path(new_path).name}"
            except Exception as e:
                msg = f"{idx}/{total}: Error converting {Path(path).name} – {e}"
            self.status.config(text=msg)
            self.progress['value'] = idx
        self.paths.clear()
        self.update_listbox()
        self.progress['value'] = 0
        messagebox.showinfo("Done", "All conversions completed.")
