from storage import load_tasks, save_tasks
from utils import sort_tasks
from task_manager import add_task, view_tasks, edit_task, delete_task, mark_completed
 
def main():
    tasks = load_tasks()
    
    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Edit Task")
        print("4. Delete Task")
        print("5. Mark Task Completed")
        print("6. Sort Tasks")
        print("7. Save & Exit")
 
        choice = input("Enter your Choose: ")
 
 
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            edit_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            mark_completed(tasks)
        elif choice == "6":
            sort_tasks(tasks)
        elif choice == "7":
            save_tasks(tasks)
            print("data saved & exit")
            break
        else:
            print("invalid choice please choose the correct choice")
             
 
main()