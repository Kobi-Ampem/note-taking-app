import os
from datetime import datetime

NOTES_DIR = 'notes'

def display_menu():
    print("\nNote-Taking App")
    print("-" * 20)
    print("1. View All Notes")
    print("2. Add a Note")
    print("3. Delete a Note")
    print("4. Exit")

def ensure_notes_dir():
    if not os.path.exists(NOTES_DIR):
        os.makedirs(NOTES_DIR)

def view_notes():
    ensure_notes_dir()
    files = sorted(os.listdir(NOTES_DIR))
    if not files:
        print("\nNo notes found.")
        return

    print("\nYour Notes:")
    print("-" * 20)
    for filename in files:
        path = os.path.join(NOTES_DIR, filename)
        with open(path, 'r') as file:
            content = file.read().strip()
            title = filename[:-4]
            print(f"\n📄 {title}")
            print("-" * (len(title) + 3))
            print(content if content else "(Empty note)")
            print("-" * 20)

def add_notes():
    ensure_notes_dir()
    note_title = input("Enter the note title: ").strip()
    if not note_title:
        print("❌ Title cannot be empty.")
        return

    note_path = os.path.join(NOTES_DIR, f"{note_title}.txt")
    mode = 'w'

    if os.path.exists(note_path):
        choice = input(f"Note '{note_title}' exists. (A)ppend or (O)verwrite? ").strip().lower()
        if choice == 'a':
            mode = 'a'
        elif choice == 'o':
            mode = 'w'
        else:
            print("❌ Invalid option. Cancelling.")
            return

    note_content = input("Enter the note content:\n")
    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")

    with open(note_path, mode) as file:
        if mode == 'a':
            file.write(f"\n{timestamp}\n{note_content}\n")
        else:
            file.write(f"{timestamp}\n{note_content}\n")

    print(f"\n✅ Note '{note_title}' saved successfully.")

def delete_notes():
    ensure_notes_dir()
    note_title = input("Enter the title of the note to delete: ").strip()
    note_path = os.path.join(NOTES_DIR, f"{note_title}.txt")

    if os.path.exists(note_path):
        confirm = input(f"Are you sure you want to delete '{note_title}'? (y/n): ").strip().lower()
        if confirm == 'y':
            os.remove(note_path)
            print(f"\n🗑️ Note '{note_title}' deleted.")
        else:
            print("\nCancelled.")
    else:
        print(f"\n❌ Note '{note_title}' does not exist.")

def main():
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == '1':
            view_notes()
        elif choice == '2':
            add_notes()
        elif choice == '3':
            delete_notes()
        elif choice == '4':
            print("\n👋 Exiting the Note-Taking App. Goodbye!")
            break
        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 4.")

if __name__ == '__main__':
    main()
