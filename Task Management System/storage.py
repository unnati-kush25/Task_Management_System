import csv
import os
from task_manager import Task
 
FILE_NAME = "tasks.csv"
 
# -------- LOAD TASKS ----------
def load_tasks():
    tasks = []
 
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                task = Task(
                    row["id"],
                    row["title"],
                    row["description"],
                    row["priority"],
                    row["due_date"],
                    row["completed"],
                    row["created_date"]
                )
                tasks.append(task)
 
    return tasks
 
 
# -------- SAVE TASKS ----------
def save_tasks(tasks):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = [
            "id", "title", "description",
            "priority", "due_date",
            "completed", "created_date"
        ]
 
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
 
        for task in tasks:
            writer.writerow(task.to_dict())