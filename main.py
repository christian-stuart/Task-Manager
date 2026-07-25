from database import create_table 
from database import add_task_to_database
from database import get_all_tasks
from database import complete_task_in_database
from database import delete_task_from_database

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

    add_task_to_database(title)

    print("Task added successfully.")


def view_tasks():
    tasks = get_all_tasks

    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks")

    for task in tasks:
        task_id = task[0]
        title = task[1]
        completed = task [2]

        status = "Completed" if completed else "Pending"
        print(f"{task_id}. {title} - {status}")

def complete_task():
    tasks = get_all_tasks()

    if not tasks:
        print("No tasks available.")
        return
    view_tasks()

    try:
        task_id = int(input("Enter the task ID to complete: "))
        valid_ids = [task[0] for task in tasks]

        if task_id not in valid_ids:
            print("Invalid task ID.")
            return
        complete_task_in_database(task_id)
        print("Task completed.")

    except ValueError:
        print("Please enter a valid number.")

def delete_task():
    tasks = get_all_tasks()

    if not tasks:
        print("No tasks available.")
        return

    view_tasks()

    try:
        task_id = int(input("Enter the task ID to delete: "))

        valid_ids = [task[0] for task in tasks]

        if task_id not in valid_ids:
            print("Invalid task ID.")
            return

        delete_task_from_database(task_id)
        print("Task deleted successfully.")

    except ValueError:
        print("Please enter a valid number.")

def main():
    create_table()

    while True:
        display_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            complete_task()

        elif choice == "4":
            delete_task()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Choose 1-5.")


if __name__ == "__main__":
    main()