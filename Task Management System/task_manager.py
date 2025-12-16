from datetime import datetime
 
# -------- TASK Class -------------
 
class Task:
    def __init__(self, task_id, title, description, priority, due_date = None, completed = False, created_date=None):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.due_date = due_date
        self.completed = completed
        self.created_date = created_date
 
 
 # ------- task to convert in dictionary -----
       
    def to_dict(self):
     return {
        "id": self.task_id,
        "title": self.title,
        "description": self.description,
        "priority": self.priority,
        "due_date": self.due_date,
        "completed": self.completed,
        "created_date": self.created_date
    }
   
         
 
 
# -------------- ADD TASK ------------------
 
def add_task(tasks):
    title = input("Enter title: ")
    description = input("Enter description: ")
    priority = input("Priority (low/medium/high): ").lower()
    due_date = input("Enter due date (YYYY-MM-DD): ")
    created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    task_id = str(len(tasks) + 1)
 
    task  = Task(task_id, title, description, priority, due_date, "False", created_date)
    tasks.append(task)
    print("Task added Successfully")
 
#  ---------------------VIEW TASK ----------------
 
def view_tasks(tasks):
    if not tasks:
        print("No tasks found")
        return
 
    for task in tasks:
        print("\n--------------------")
        print("ID:", task.task_id)
        print("Title:", task.title)
        print("Description:", task.description)
        print("Priority:", task.priority)
        print("Due Date:", task.due_date)
        print("Completed:", task.completed)
        print("Created Date:", task.created_date)
 
 
 
#-------------------------EDIT TASK --------------------
 
def edit_task(tasks):
    task_id = input("Enter task ID to edit: ")
 
    for task in tasks:
        if task.task_id == task_id:
            task.title = input("New title: ")
            task.description = input("New description: ")
            task.priority = input("New priority: ").lower()
            task.due_date = input("New due date:")
            print("Task updated successfully")
            return
 
    print("Task not found")
 
 
# ------------------------- DELETE TASK --------------------------
 
def delete_task(tasks):
    task_id = input("Enter task ID to delete: ")
 
    for task in tasks:
        if task.task_id == task_id:
            tasks.remove(task)
            print("Task deleted successfully")
            return
 
    print("Task not found")
 
# -------------------------- Mark Completed --------------------
 
def mark_completed(tasks):
    task_id = input("Enter task ID to mark completed: ")
 
    for task in tasks:
        if task.task_id == task_id:
            task.completed = True
            print("Task marked as completed")
            return
 
    print("Task not found")
 