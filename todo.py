
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("My To-Do List")
root.geometry("400x450")
              
heading = tk.Label(root, text="MY TO-DO LIST",
                   font=("Arial", 20, "bold"))
heading.pack(pady=15)

task_entry = tk.Entry(root, width=30, font=("Arial", 12))
task_entry.pack(pady=10)

tasks = []

def add_task():
    task = task_entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Enter a task")
    else:
        tasks.append(task)
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)


def delete_task():
    selected = task_list.curselection()

    if selected:
        task_list.delete(selected[0])
        tasks.pop(selected[0])
    else:
        messagebox.showwarning("Warning", "Select a task")


def complete_task():
    selected = task_list.curselection()

    if selected:
        index = selected[0]
        task = task_list.get(index)

        if not task.startswith("Done - "):
            task_list.delete(index)
            task_list.insert(index, "Done - " + task)
            tasks[index] = "Done - " + task
    else:
        messagebox.showwarning("Warning", "Select a task")


add_button = tk.Button(root, text="Add Task",
                       command=add_task)
add_button.pack(pady=5)

task_list = tk.Listbox(root, width=35, height=12,
                       font=("Arial", 12))
task_list.pack(pady=15)

complete_button = tk.Button(root, text="Complete Task",
                            command=complete_task)
complete_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task",
                          command=delete_task)
delete_button.pack(pady=5)

root.mainloop()
