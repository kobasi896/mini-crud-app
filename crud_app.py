import sqlite3

conn = sqlite3.connect('tasks.db')  # Create a database file named tasks.db
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS tasks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    status TEXT NOT NULL
)
''')
conn.commit()

def add_task(name):
    cursor.execute("INSERT INTO tasks(name, status) VALUES (?, ?)", (name, "Pending"))
    conn.commit()
    print(f"Task added: {name}")

def list_tasks():
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    if not rows:
        print("No tasks found!")
        return
    for row in rows:
        print(f"{row[0]}. {row[1]} [{row[2]}]")

def mark_done(task_id):
    cursor.execute("UPDATE tasks SET status = 'Done' WHERE id = ?", (task_id,))
    conn.commit()
    print(f"Task {task_id} marked as done.")

def delete_task(task_id):
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    print(f"Task {task_id} deleted.")

def main():
    while True:
        print("\n--- Mini CRUD App ---")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter task name: ")
            add_task(name)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            task_id = int(input("Enter task ID to mark done: "))
            mark_done(task_id)
        elif choice == "4":
            task_id = int(input("Enter task ID to delete: "))
            delete_task(task_id)
        elif choice == "5":
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()        
