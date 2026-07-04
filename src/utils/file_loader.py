"""Utility functions for safe and clean local file operations."""

from pathlib import Path
from src.core.exceptions import DataFileError


def read_text_file(file_path: Path) -> str:
    """Reads a text file safely with UTF-8 encoding.

    Args:
        file_path: The Path object pointing to the file to read.

    Returns:
        str: Entire content of the file.

    Raises:
        DataFileError: If the file does not exist, is not a file, or fails to read.
    """
    if not file_path.exists():
        raise DataFileError(f"Target file does not exist: {file_path}")

    if not file_path.is_file():
        raise DataFileError(f"Target path exists but is not a file: {file_path}")

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError as e:
        raise DataFileError(
            f"Encoding issue while reading file {file_path.name}: {e}"
        ) from e
    except Exception as e:
        raise DataFileError(
            f"Failed to read file {file_path.name}: {e}"
        ) from e
