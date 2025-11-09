import shutil
from pathlib import Path
from datetime import datetime
from .utils import loading

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Documents": [".pdf", ".docx", ".txt", ".pptx", ".xlsx"],
    "Music": [".mp3", ".wav"],
}

def sort_by_type(folder: Path):
    """Sort files into folders based on file type."""
    loading("Sorting files by type")
    for item in folder.iterdir():
        if item.is_file():
            moved = False
            for category, extensions in FILE_TYPES.items():
                if item.suffix.lower() in extensions:
                    target_folder = folder / category
                    target_folder.mkdir(exist_ok=True)
                    shutil.move(str(item), str(target_folder / item.name))
                    moved = True
                    break
            if not moved:
                other_folder = folder / "Others"
                other_folder.mkdir(exist_ok=True)
                shutil.move(str(item), str(other_folder / item.name))
    print("✅ Sorting complete!\n")

def sort_by_date(folder: Path):
    """Sort files into folders by year and month of creation."""
    loading("Sorting files by date")
    for item in folder.iterdir():
        if item.is_file():
            try:
                timestamp = item.stat().st_ctime
                date = datetime.fromtimestamp(timestamp)
                folder_name = date.strftime("%Y-%m")
                target_folder = folder / folder_name
                target_folder.mkdir(exist_ok=True)
                shutil.move(str(item), str(target_folder / item.name))
            except Exception as e:
                print(f"⚠️ Could not move {item.name}: {e}")
    print("✅ Sorting complete!\n")
