import os
from pathlib import Path
from .utils import loading

def delete_empty(folder: Path):
    """Delete all empty subfolders recursively."""
    loading("Deleting empty folders")
    removed_count = 0
    for root, dirs, _ in os.walk(folder, topdown=False):
        for d in dirs:
            dir_path = Path(root) / d
            try:
                if not any(dir_path.iterdir()):
                    dir_path.rmdir()
                    removed_count += 1
            except Exception:
                pass
    print(f"✅ Removed {removed_count} empty folders.\n")
