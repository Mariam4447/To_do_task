tasks = {}

def add_task():
    task_name = input("Enter task name: ")
    task_hertakanutyun = input("Enter. (low, Medium, High): ")
    tasks[task_name] = task_hertakanutyun
    print(f"Task '{task_name}' added in  '{task_hertakanutyun}'. ")

def view_tasks():
    if not tasks:
        print("No tasks available: ")
    else:
        print("Current Tasks: ")
        for task, task_hertakanutyun in tasks.items():
            print(f"{tasks} hertakanutyuny {task_hertakanutyun}")

def remove_tasks():
    if not tasks:
        print("No tasks available to remove: ")
        return
    
    task_to_remove = input("Enter the task name to temove: ")
    if task_to_remove in tasks:
        tasks.pop(task_to_remove)
        print(f"Task '{task_to_remove}' removed: ")
    else:
        print(f"task '{task_to_remove}")

while True:
    print("Tasks system: ")
    print("1. Add Tasks")
    print("2. View Task: ")
    print("3. Remove Task: ")
    print("4. Exit ")

    choice = input("Enter your choice (1, 2, 3 or 4):")
    if choice == '1':
        add_task()

    if choice == '2':
        view_tasks()

    elif choice == '3':
        remove_tasks()

    elif choice == '4':
        print("Exiting the task management dystem. Goodbye! ")
        break

    else:
        print("Invalid choice. Please enter 1, 2, 3 or 4. ")