# todo.py
# ------------------------------
# Python CLI To-Do List Application
# Author: [Amisha K S]
# Internship Task 2
# ------------------------------

import os

TASK_FILE='tasks.txt'

def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []
    
    with open(TASK_FILE,"r") as file:
        tasks=[line.strip() for line in file.readlines()]
    return tasks

def save_tasks(tasks):
    with open(TASK_FILE,"w") as file:
        for task in tasks:
            file.write(task + "\n")
            
def display_menu():
    print("\n====== TO-DO LIST MENU======")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")
    print("=============================")         
    
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour Tasks: ")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")  
        
def add_task(tasks):
    new_task =input("Enter the new task: ").strip()
    if new_task:
        tasks.append(new_task)
        save_tasks(tasks)
        print("Task added successfully!")
    else:
        print("Task cannot be empty!")
  
def remove_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    
    try:
        task_no = int(input("Enter task number to remove: "))
        if 1<=task_no<=len(tasks):
            removed=tasks.pop(task_no-1)
            save_tasks(tasks)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number.")
     
def main():
    print("Welcome to your CLI To-Do App!")
    tasks=load_tasks()

    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
    
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Exiting.....Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")
        
if __name__ =="__main__":
    main()
            
            
                                              