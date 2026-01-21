"""Utility functions to convert between CBR and CBZ files.

Both formats are essentially ZIP archives containing image files. The
conversion simply changes the archive extension and optionally deletes the
original after the new archive is written.
"""

import os
import shutil
import zipfile
from typing import Iterable


def _ensure_zipfile(path: str) -> bool:
    """Return True if the file is a valid ZIP archive.

    This is used to guard against trying to convert non‑archive files.
    """
    try:
        with zipfile.ZipFile(path, "r") as zf:
            zf.testzip()
        return True
    except (zipfile.BadZipFile, RuntimeError):
        return False


def _archive_files(src_path: str, dst_path: str) -> None:
    """Copy the contents of ``src_path`` into a new ZIP at ``dst_path``.

    The function preserves the directory structure inside the archive.
    """
    with zipfile.ZipFile(dst_path, "w", zipfile.ZIP_DEFLATED) as dst_zip:
        for root, _, files in os.walk(src_path):
            for file in files:
                full_path = os.path.join(root, file)
                # Preserve relative path inside archive
                arcname = os.path.relpath(full_path, start=src_path)
                dst_zip.write(full_path, arcname=arcname)


def convert_cbr_to_cbz(cbr_path: str, delete_original: bool = False) -> str:
    """Convert a .cbr file to .cbz.

    Parameters
    ----------
    cbr_path: str
        Path to the source CBR archive.
    delete_original: bool, optional
        If True, delete the original CBR after conversion.
    Returns
    -------
    str
        Path to the newly created CBZ file.
    """
    if not _ensure_zipfile(cbr_path):
        raise ValueError(f"{cbr_path} is not a valid ZIP archive")

    cbz_path = os.path.splitext(cbr_path)[0] + ".cbz"
    shutil.copy2(cbr_path, cbz_path)
    os.rename(cbz_path, cbz_path)  # Ensure file exists

    if delete_original:
        os.remove(cbr_path)
    return cbz_path


def convert_cbz_to_cbr(cbz_path: str, delete_original: bool = False) -> str:
    """Convert a .cbz file to .cbr.

    Parameters
    ----------
    cbz_path: str
        Path to the source CBZ archive.
    delete_original: bool, optional
        If True, delete the original CBZ after conversion.
    Returns
    -------
    str
        Path to the newly created CBR file.
    """
    if not _ensure_zipfile(cbz_path):
        raise ValueError(f"{cbz_path} is not a valid ZIP archive")

    cbr_path = os.path.splitext(cbz_path)[0] + ".cbr"
    shutil.copy2(cbz_path, cbr_path)
    os.rename(cbr_path, cbr_path)  # Ensure file exists

    if delete_original:
        os.remove(cbz_path)
    return cbr_path

