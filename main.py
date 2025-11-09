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
            print("👋 Exiting... Goodbye!")
            time.sleep(1)
            clear()
            break
        else:
            print("❌ Invalid choice. Try again.\n")

        input("Press Enter to return to the main menu...")

if __name__ == "__main__":
    main_menu()
