tasks = []

def show_menu():
    print("\n--- TO-DO LIST MANAGER ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

while True:
    show_menu()

    choice = input("Enter your choice: ")

    if choice == "5":
        print("Exiting application...")
        break
    else:
        print("Feature not implemented yet.")

def delete_task():
    view_tasks()

    try:
        index = int(input("Enter task number to delete: "))

        if index < 1 or index > len(tasks):
            print("Invalid task number.")
            return

        tasks.pop(index - 1)
        print("Task deleted successfully!")

    except ValueError:
        print("Please enter a valid number.")