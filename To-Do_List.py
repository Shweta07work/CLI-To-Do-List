print("=" * 20)
print("To-Do List")
print("=" * 20)

Task = []
Completed = []

while True:

    print("\n1. Add Task")
    print("2. View Task")
    print("3. Complete Task")
    print("4. Remove Task")
    print("5. Exit")

    User_Choice = int(input("Enter your number: "))

    if User_Choice == 1:

        Enter_Task = input("Enter Your Task: ")
        Task.append(Enter_Task)
        Completed.append(False)
        print("Task Added Successfully!")

    elif User_Choice == 2:
        print("\nYour Tasks:")
        if len(Task) == 0:
            print("No tasks available.")
        else:
            for number, i in enumerate(Task, start=1):
                if Completed[number - 1] == False:
                    print(number, ".", i, "- Pending")
                else:
                    print(number, ".", i, "- Completed")

    elif User_Choice == 3:
        if len(Task) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for number, i in enumerate(Task, start=1):
                print(number, ".", i)
            Task_Number = int(input("Enter task number to complete: "))
            if 1 <= Task_Number <= len(Task):
                Completed[Task_Number - 1] = True
                print("Task Completed!")
            else:
                print("Invalid task number.")

    elif User_Choice == 4:
        if len(Task) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for number, i in enumerate(Task, start=1):
                print(number, ".", i)
            Task_Number = int(input("Enter task number to remove: "))
            if 1 <= Task_Number <= len(Task):
                Task.pop(Task_Number - 1)
                Completed.pop(Task_Number - 1)
                print("Task Removed Successfully!")
            else:
                print("Invalid task number.")

    elif User_Choice == 5:
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid Choice!")