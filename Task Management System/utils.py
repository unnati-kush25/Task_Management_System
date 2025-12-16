def sort_tasks(tasks):
     print("1. Sort by priority")
     print("2. Sort by completed status")
 
     opt = input("Enter choice: ")
     if opt == "1":
       tasks.sort(key=lambda x:x.priority)
       print("Tasks sorted by priority")
     elif opt == "2":
        tasks.sort(key=lambda x: x.completed)
        print("Tasks sorted by status")
     else:
        print("Invalid sort option")
   