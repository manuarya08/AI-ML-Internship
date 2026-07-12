notes = []

while True:
    print("\n1. Add Note")
    print("2. View Notes")
    print("3. Delete Note")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        note = input("Enter note: ")
        notes.append(note)
        print("Note added")

    elif choice == "2":
        if len(notes) == 0:
            print("No notes found")
        else:
            for i in range(len(notes)):
                print(i + 1, ".", notes[i])

    elif choice == "3":
        if len(notes) == 0:
            print("No notes to delete")
        else:
            for i in range(len(notes)):
                print(i + 1, ".", notes[i])
            n = int(input("Enter note number to delete: "))
            notes.pop(n - 1)
            print("Note deleted")

    elif choice == "4":
        print("Thank You")
        break

    else:
        print("Invalid choice")