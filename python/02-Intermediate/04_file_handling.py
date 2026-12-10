from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent / "blog_activity.txt"

def save_activity(file_path, activity):
    # Append Activity To File
    with open(file_path, "a", encoding="utf-8") as file:
        file.write(f"{activity}\n")

def read_activity(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()

def clear_activity(file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("")
if __name__ == "__main__":
    print("=== Blog Activity Logger ===")
    print()

    while True:
        # Display Menu
        print("1. Log new activity")
        print("2. View activity log")
        print("3. Clear activity log")
        print("4. Exit")
        print()

        # Collect user selection
        user_selection = input("Select an option: ")
        print()

        # Evaluate selection
        if user_selection == "4":
            print("Goodbye")
            print()
            break
        elif user_selection == "1":
            activity = input("Enter activity: ").strip()
            print()

            if not activity:
                print("Please input a valid activity.")
                print()
            else:
                saved_activity = save_activity(FILE_PATH, activity)
                print("Activity successfully saved!")
                print()
        elif user_selection == "2":
            try:
                content = read_activity(FILE_PATH)
            except FileNotFoundError:
                print("Activity log does not exist yet.")
                print()
            else:
                if content == "":
                    print("No activity to display.")
                    print()
                else:
                    print("=== Activity Log ===")
                    print()
                    
                    print(content)
                    print()
                    
                    print("Previously saved data succesfully retrieved.")
                    print()
        elif user_selection == "3":
            confirmation = input("Confirm you would like to clear activity (y/n: ").strip().lower()
            print()

            if confirmation == "n":
                print("Activity will not be cleared")
                print()
            elif confirmation == "y":
                clear_activity(FILE_PATH)
                print("Activity log successfully clear.")
                print()
            else:
                print("Please select a valid option.")
                print()
        else:
            print("Please select a valid option.")
            print()
