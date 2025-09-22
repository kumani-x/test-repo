tasks = []

while True:
    print("\nTo-Do List")
    print("1) Add task")
    print("2) View tasks")
    print("3) Remove task")
    print("0) Quit")
    
    choice = input("Choose: ")
    
    if choice == "1":
        task = input("Enter a task: ")
        tasks.append(task)
        print(f"'{task}' has been added!")
    
    elif choice == "2":
        if tasks:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
        else:
            print("Your to-do list is empty.")
    
    elif choice == "3":
        if tasks:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
            try:
                task_num = int(input("Enter the number of the task to remove: "))
                if 1 <= task_num <= len(tasks):
                    removed = tasks.pop(task_num - 1)
                    print(f"'{removed}' has been removed!")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
        else:
            print("Your to-do list is empty.")
    
    elif choice == "0":
        print("Goodbye!")
        break
    
    else:
        print("Invalid choice. Please select 0, 1, 2, or 3.")


