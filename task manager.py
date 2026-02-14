import os

#file to store tasks
FILE_NAME = "tasks.txt"

#load task from file
def load_tasks():
    """Load tasks from the file."""
    tasks = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as file:
          for line in file:
              task1_id , task_title , status = line.strip().split(" | ")
              tasks[int(task1_id)] = {"title": task_title, "status": status}
    return tasks
    
    #save task to file
def save_tasks(tasks):
    with open(FILE_NAME, 'w') as file:
        for task_id, task_info in tasks.items():
            file.write(f"{task_id} | {task_info['title']} | {task_info['status']}\n")

#add task
def add_task(tasks):
    title = input("Enter task title")
    taskid = max(tasks.keys(), default=0) + 1
    tasks[taskid] = {"title": title, "status": "pending"}
    print(f"Task '{title}' added with ID {taskid}")

#view tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for task_id, task_info in tasks.items():
            print(f"ID: {task_id} | Title: {task_info['title']} | Status: {task_info['status']}")

#mark task as completed
def mark_task_completed(tasks):
    task_id = int(input("Enter task ID to mark as completed: "))
    if task_id in tasks:
        tasks[task_id]['status'] = 'completed'
        print(f"Task ID {task_id} marked as completed.")
    else:
        print("Task not found.")

#delete task
def delete_task(tasks):
    task_id = int(input("Enter task ID to delete: "))
    if task_id in tasks:
        del tasks[task_id]
        print(f"Task ID {task_id} deleted.")
    else:
        print("Task not found.")
           
#main function
def main():
    tasks = load_tasks()
    while True:
        print("\nTask Manager")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_task_completed(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            save_tasks(tasks)
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()