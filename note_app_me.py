import os

def display_menu():
    print("\nNote-taking App\n")
    print("1. View Notes")
    print("2. Add Notes")
    print("3. Delete Notes")
    print("4. Exit")

def view_notes():
    print("\nExisting notes: ")
    notes_dir = 'notes'
    if not os.path.exists(notes_dir):
        print("\nNo note with such name.")
        return
    for filename in os.listdir(notes_dir):
        with open(os.path.join(notes_dir, filename), 'r') as file:
            content = file.read()
            print(f"\n{filename[:-4]}: {content}")

def add_notes():
    note_title = input("Enter the note title: ")
    note_content = input("\nEnter the note content: ")

    notes_dir = 'notes'
    if not os.path.exists(notes_dir):
        os.makedirs(notes_dir)

    note_path = os.path.join(notes_dir, f"{note_title}.txt")
    with open(note_path, 'a') as file:
        file.write(f"{note_content}\n")
    print(f"\nNote {note_title} added succesfully.")

def delete_notes():
    note_title = input("\nEnter the title of the note to delete: ")
    notes_dir = 'notes'
    note_path = os.path.join(notes_dir, f"{note_title}.txt")

    if os.path.exists(note_path):
        os.remove(note_path)
        print(f"\nNote '{note_title}' deleted successfully.")
    elif not os.path.exists(note_path):
        print(f"\nNote '{note_title}' does not exist.")

def main():

    while True:
        display_menu()
        choice = input("\nEnter viewer choice (1-4): ")
        if choice == '1':
            view_notes()
        elif choice == '2':
            add_notes()
        elif choice == '3':
            delete_notes()
        elif choice == '4':
            print("\nExiting the note-taking app. Goodbye.")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1  and 4.")


if __name__ == '__main__':
    main()


