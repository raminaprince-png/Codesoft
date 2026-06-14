# To-Do List App
# Author: Prince Ramina
# CodSoft Python Internship - Task 1

todo_list = []

def display_tasks():
    if not todo_list:
        print("\n  Your list is empty. Add something!")
        return
    print("\n======= TO-DO LIST =======")
    for idx, item in enumerate(todo_list, 1):
        check = "✔" if item["completed"] else "○"
        print(f"  {idx}. [{check}] {item['title']}")
    print("==========================")

def add_task():
    title = input("Task name: ").strip()
    if not title:
        print("  Can't add an empty task.")
        return
    todo_list.append({"title": title, "completed": False})
    print(f"  Added: '{title}'")

def complete_task():
    display_tasks()
    if not todo_list:
        return
    try:
        pick = int(input("Which task did you finish? (number): "))
        if 1 <= pick <= len(todo_list):
            todo_list[pick - 1]["completed"] = True
            print(f"  Great job finishing '{todo_list[pick-1]['title']}'!")
        else:
            print("  That number doesn't exist.")
    except ValueError:
        print("  Please type a number.")

def edit_task():
    display_tasks()
    if not todo_list:
        return
    try:
        pick = int(input("Which task to edit? (number): "))
        if 1 <= pick <= len(todo_list):
            new_title = input("New name: ").strip()
            if new_title:
                old = todo_list[pick - 1]["title"]
                todo_list[pick - 1]["title"] = new_title
                print(f"  Renamed '{old}' → '{new_title}'")
            else:
                print("  Name can't be empty, keeping old one.")
        else:
            print("  That number doesn't exist.")
    except ValueError:
        print("  Please type a number.")

def remove_task():
    display_tasks()
    if not todo_list:
        return
    try:
        pick = int(input("Which task to remove? (number): "))
        if 1 <= pick <= len(todo_list):
            gone = todo_list.pop(pick - 1)
            print(f"  Removed: '{gone['title']}'")
        else:
            print("  That number doesn't exist.")
    except ValueError:
        print("  Please type a number.")

def main():
    print("=============================")
    print("   Welcome to Your To-Do App  ")
    print("=============================")

    menu = {
        "1": ("View Tasks", display_tasks),
        "2": ("Add Task", add_task),
        "3": ("Mark as Done", complete_task),
        "4": ("Edit Task", edit_task),
        "5": ("Remove Task", remove_task),
    }

    while True:
        print("\nWhat do you want to do?")
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")
        print("  6. Exit")

        choice = input("\n>> ").strip()

        if choice == "6":
            print("\n  See you later! Keep being productive.")
            break
        elif choice in menu:
            menu[choice][1]()
        else:
            print("  Hmm, that's not a valid option. Try again.")

if __name__ == "__main__":
    main()
