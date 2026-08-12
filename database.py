import sqlite3  # Used to create and interact with the SQLite database


# Name of the database file
DATABASE_NAME = "tasks.db"


# Creates and returns a connection to the database
def create_connection():
    return sqlite3.connect(DATABASE_NAME)


# Creates the tasks table if it does not already exist
def create_table():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0
        )
        """
    )

    # Save changes and close the database connection
    connection.commit()
    connection.close()


# Adds a new task to the database
def add_task_to_database(title):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO tasks (title)
        VALUES (?)
        """,
        (title,)
    )

    connection.commit()
    connection.close()


# Retrieves all tasks stored in the database
def get_all_tasks():
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT id, title, completed
        FROM tasks
        ORDER BY id
        """
    )

    # Store all returned task records
    tasks = cursor.fetchall()

    connection.close()

    return tasks


# Marks a selected task as completed
def complete_task_in_database(task_id):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET completed = 1
        WHERE id = ?
        """,
        (task_id,)
    )

    connection.commit()
    connection.close()


# Deletes a selected task from the database
def delete_task_from_database(task_id):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        DELETE FROM tasks
        WHERE id = ?
        """,
        (task_id,)
    )

    connection.commit()
    connection.close()