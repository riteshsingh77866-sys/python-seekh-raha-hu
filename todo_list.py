# Simple To-Do List App
# CodSoft Internship Project

tasks = []

def show_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\nYour To-Do List:")
        for i in range(len(tasks)):
            print(i + 1, ".", tasks[i])

while True:
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        show_tasks()

    elif choice == "3":
        show_tasks()

        if len(tasks) != 0:
            try:
                num = int(input("Enter task number to remove: "))
                if num >= 1 and num <= len(tasks):
                    removed = tasks.pop(num - 1)
                    print("Task removed:", removed)
                else:
                    print("Invalid task number.")
            except:
                print("Please enter a valid number.")

    elif choice == "4":
        print("Thank you for using the To-Do List App.")
        break

    else:
        print("Invalid choice! Please try again.")
        
