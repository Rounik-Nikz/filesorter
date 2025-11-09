import os
import time
from pathlib import Path

def clear():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def loading(message="Processing"):
    """Simple loading animation."""
    print(f"{message}", end="", flush=True)
    for _ in range(3):
        print(" •", end="", flush=True)
        time.sleep(0.4)
    print()  # new line

def get_common_folders():
    """Return common Windows folders."""
    home = Path.home()
    return {
        "Downloads": home / "Downloads",
        "Documents": home / "Documents",
        "Desktop": home / "Desktop"
    }

def get_folder_choice():
    """Interactive folder selection menu."""
    clear()
    print("==============================")
    print("      SELECT A FOLDER")
    print("==============================\n")

    common_folders = get_common_folders()
    options = list(common_folders.keys()) + ["Custom path", "Current directory"]

    for i, name in enumerate(options, 1):
        print(f"{i}. {name}")
    print()

    choice = input("Enter your choice (1–5): ").strip()
    clear()

    try:
        choice = int(choice)
        if 1 <= choice <= len(common_folders):
            folder = common_folders[options[choice - 1]]
        elif choice == len(common_folders) + 1:
            folder = Path(input("Enter custom folder path: ").strip())
        elif choice == len(common_folders) + 2:
            folder = Path.cwd()
        else:
            print("❌ Invalid choice. Using current directory.")
            folder = Path.cwd()
    except ValueError:
        print("❌ Invalid input. Using current directory.")
        folder = Path.cwd()

    if not folder.exists():
        print("❌ Folder not found. Using current directory instead.")
        folder = Path.cwd()

    print(f"📁 Using folder: {folder}\n")
    return folder
