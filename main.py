from database import create_table #database, sqlite3

def display_menu():
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")


def add_task(tasks):
    title = input("Enter the task: ").strip()

    if not title:
        print("Task cannot be empty.")
        return

    task = {
        "title": title,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully.")


def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks")

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['title']} - {status}")


def complete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    view_tasks(tasks)

    try:
        task_number = int(input("Enter the task number to complete: "))
        task_index = task_number - 1

        if task_index < 0 or task_index >= len(tasks):
            print("Invalid task number.")
            return

        tasks[task_index]["completed"] = True
        print("Task marked as completed.")

    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    if not tasks:
        print("No tasks available.")
        return

    view_tasks(tasks)

    try:
        task_number = int(input("Enter the task number to delete: "))
        task_index = task_number - 1

        if task_index < 0 or task_index >= len(tasks):
            print("Invalid task number.")
            return

        deleted_task = tasks.pop(task_index)
        print(f"Deleted: {deleted_task['title']}")

    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = []

    while True:
        display_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose 1-5.")


if __name__ == "__main__":
    create_table()
    main()