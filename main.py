
from task_manager import add_task, List_task, delete_task, mark_complete


def pause():
    input("Press Enter to continue...")
def main():
    print ("-----------------------------------")
    print("Welcome to Task Manager")
    while True:
        print("---------------------------------")
        print ("1. Add Task")
        print ("2. List Task")
        print ("3. Delete Task")
        print ("4. Mark Task as Complete")
        print("-------------------------------")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            task_name = input("Enter task name: ")
            description = input("Enter description: ")
            due_date = input("Enter due date: in format( YYYY-MM-DD  ) ")
            add_task( task_name, description, due_date)
            
            print("Task added successfully")
        elif choice == 2:
            print(List_task())
            pause()
        elif choice == 3:
            task_id = int(input("Enter task id: "))
            delete_task(task_id)
            print("Task deleted successfully")
            pause()
        elif choice == 4:
            task_id = int(input("Enter task id: "))
            mark_complete(task_id)
            pause()
        else: print("Invalid choice. Please try again.")
    

main()