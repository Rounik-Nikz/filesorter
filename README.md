# **File Sorter CLI – Interactive File Management Tool**

---

### **1. Problem Statement**

Modern computer users often accumulate large numbers of unorganized files in directories such as **Downloads**, **Desktop**, and **Documents**.
Over time, this leads to:

* Cluttered folders
* Difficulty in finding specific files
* Wasted time due to manual cleanup
* Inefficient use of storage

Manually sorting files by type or date is repetitive and error-prone.
There is a need for a simple, interactive tool that can automatically **organize files** and **clean up empty folders** directly from the command line.

---

### **2. Proposed Solution**

The proposed solution is a **Command Line Interface (CLI) File Sorter Tool**, developed in **Python**, that allows users to:

* Interactively choose actions such as sorting files or cleaning folders
* Automatically organize files by **type** or **creation date**
* Delete empty folders recursively
* Maintain a **clean, clear, and minimal interface** that refreshes between actions
* Work entirely offline and without external dependencies

The tool is modular, ensuring that code is easy to maintain, test, and extend in the future.

---

### **3. Project Structure**

```
file_sorter/
│
├── main.py                 # Entry point (menu + navigation)
│
└── modules/
    ├── __init__.py
    ├── utils.py            # Helper functions (clear, loading, folder selection)
    ├── sorter.py           # Sorting logic (by type, by date)
    └── cleaner.py          # Folder cleanup logic
```

---

### **4. Source Code**

#### **modules/utils.py**

```python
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
    print()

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
            print("Invalid choice. Using current directory.")
            folder = Path.cwd()
    except ValueError:
        print("Invalid input. Using current directory.")
        folder = Path.cwd()

    if not folder.exists():
        print("Folder not found. Using current directory instead.")
        folder = Path.cwd()

    print(f"Using folder: {folder}\n")
    return folder
```

---

#### **modules/sorter.py**

```python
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
    print("Sorting complete.\n")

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
                print(f"Could not move {item.name}: {e}")
    print("Sorting complete.\n")
```

---

#### **modules/cleaner.py**

```python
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
    print(f"Removed {removed_count} empty folders.\n")
```

---

#### **main.py**

```python
from modules.utils import clear, get_folder_choice
from modules.sorter import sort_by_type, sort_by_date
from modules.cleaner import delete_empty
import time

def main_menu():
    """Main CLI loop."""
    while True:
        clear()
        print("==============================")
        print("     FILE SORTER CLI TOOL")
        print("==============================\n")
        print("1. Sort files by type")
        print("2. Sort files by date")
        print("3. Delete empty folders")
        print("4. Exit\n")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            folder = get_folder_choice()
            sort_by_type(folder)
        elif choice == "2":
            folder = get_folder_choice()
            sort_by_date(folder)
        elif choice == "3":
            folder = get_folder_choice()
            delete_empty(folder)
        elif choice == "4":
            clear()
            print("Exiting... Goodbye.")
            time.sleep(1)
            clear()
            break
        else:
            print("Invalid choice. Try again.\n")

        input("Press Enter to return to the main menu...")

if __name__ == "__main__":
    main_menu()
```

---

### **5. Code Explanation**

#### **a. `main.py`**

* Acts as the program’s **entry point**.
* Displays a clear main menu and processes user input.
* Calls the corresponding functions from other modules depending on the user’s choice.
* Uses `clear()` to keep the CLI interface clean and easy to read.

#### **b. `utils.py`**

* Contains all **helper functions** used across the program:

  * `clear()` refreshes the terminal window.
  * `loading()` shows a short animated indicator for processing steps.
  * `get_folder_choice()` allows the user to select from common Windows folders or specify a custom directory.
* Ensures consistent and readable terminal output.

#### **c. `sorter.py`**

* Handles all **sorting operations**:

  * `sort_by_type()` groups files by file extensions into folders such as *Images*, *Documents*, *Videos*, etc.
  * `sort_by_date()` organizes files by their creation month and year (e.g., *2025-11*).
* Uses `shutil.move()` to physically move files into their new folders.

#### **d. `cleaner.py`**

* Handles the **removal of empty directories**.
* Recursively checks all subfolders and deletes them if they contain no files.
* Prints a summary of how many folders were removed.

---

### **6. Execution Steps**

1. Open a terminal or PowerShell window inside the `file_sorter` directory.
2. Run the following command:

   ```
   python main.py
   ```
3. The main menu appears:

   ```
   1. Sort files by type
   2. Sort files by date
   3. Delete empty folders
   4. Exit
   ```
4. Select an option.
5. The screen will automatically clear between steps, and the tool will return to the main menu after each operation.

---

### **7. Sample Output**

```
==============================
     FILE SORTER CLI TOOL
==============================

1. Sort files by type
2. Sort files by date
3. Delete empty folders
4. Exit

Enter your choice: 1

==============================
      SELECT A FOLDER
==============================

1. Downloads
2. Documents
3. Desktop
4. Custom path
5. Current directory

Enter your choice (1–5): 1
Using folder: C:\Users\Rounik\Downloads

Sorting files by type • • •
Sorting complete.

Press Enter to return to the main menu...
```

---

### **8. Key Takeaways**

| Concept              | Description                                                 |
| -------------------- | ----------------------------------------------------------- |
| **Pathlib**          | Used for cross-platform path handling                       |
| **Shutil**           | Moves files between folders                                 |
| **OS & Time**        | Used for console clearing and progress delay                |
| **Modular Design**   | Each function is separated logically for better maintenance |
| **User Interaction** | Fully interactive CLI with minimal typing and clean display |

---

### **9. Conclusion**

The **File Sorter CLI Tool** is an efficient Python-based command line application designed to automatically organize and manage files.
It provides a simple and interactive way to sort files by type or date and remove empty folders while maintaining a clean terminal interface.
Its modular structure allows for easy updates, scalability, and code readability.

This project demonstrates the application of core Python modules such as `os`, `shutil`, `pathlib`, and `datetime` to solve practical file management problems efficiently.