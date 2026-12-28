tasks = []

while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Complete Task")
    print("5. Delete Task")
    print("6. Exit")

    choice = input("Enter your choice: ")
    
    if choice == "1":
        task = input("Enter your new task: ")
        tasks.append({"task": task, "completed": False})
        print("Task added successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks):
                status = "Completed" if task["completed"] else "Pending"
                print(i + 1, ".", task["task"], "-", status)

    elif choice == "3":
        for i, task in enumerate(tasks):
            print(i + 1, ".", task["task"])

        num = int(input("Enter task number to update: "))

        if 1 <= num <= len(tasks):
            new_task = input("Enter updated task: ")
            tasks[num - 1]["task"] = new_task
            print("Task updated successfully!")
        else:
            print("Invalid task number.")

    elif choice == "4":
        num = int(input("Enter task number to complete: "))

        if 1 <= num <= len(tasks):
            tasks[num - 1]["completed"] = True
            print("Task completed!")

        else:
            print("Invalid task number.")

    elif choice == "5":
        num = int(input("Enter task number to delete: "))

        if 1 <= num <= len(tasks):
            tasks.pop(num - 1)
            print("Task deleted successfully!")

        else:
            print("Invalid task number.")

    elif choice == "6":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice. Please try again.")
