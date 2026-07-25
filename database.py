import sqlite3

DATABASE_NAME = "tasks.db"

def create_connection():
    return sqlite3.connect(DATABASE_NAME)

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

    connection.commit()
    connection.close()

def add_task_to_database(title):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.executre(
        """
        INSERT INTO TASKS (title)
        VALUES (?)
        """,
        (title,)
    )

    connection.commit()
    cursor.commit()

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

    tasks = cursor.fetchall()

    connection.close

    return tasks

def complete_task_in_database(task_id):
    connection = create_connection()
    cursor = connection.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET completed = 1
        WHERE id = ??
        """,
        (task_id,)
    )

    connection.commit()
    connection.close()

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