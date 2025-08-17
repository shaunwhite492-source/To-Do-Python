from tkinter import *
import tkinter.messagebox

def entertask():
    """Add a new task to the listbox."""
    task = task_entry.get()  # Get the task from the entry widget
    if task != "":
        listbox_task.insert(END, task)  # Insert the task at the end of the listbox
        task_entry.delete(0, END)  # Clear the entry widget after adding
    else:
        tkinter.messagebox.showwarning("Warning", "You must enter a task!")

def deletetask():
    """Delete the selected task from the listbox."""
    try:
        selected_task_index = listbox_task.curselection()[0]  # Get the selected index
        listbox_task.delete(selected_task_index)  # Delete the selected task
    except IndexError:
        tkinter.messagebox.showwarning("Warning", "You must select a task to delete!")

def markcompleted():
    """Mark the selected task as completed."""
    try:
        selected_task_index = listbox_task.curselection()[0]  # Get the selected index
        task = listbox_task.get(selected_task_index)  # Get the task text
        listbox_task.delete(selected_task_index)  # Delete the selected task
        listbox_task.insert(END, task + " (Completed)")  # Append "Completed" and reinsert
    except IndexError:
        tkinter.messagebox.showwarning("Warning", "You must select a task to mark as completed!")

# Main Window
window = Tk()
# Giving a title
window.title("DataFlair Python To-Do List App")

# Frame widget to hold the listbox and the scrollbar
frame_task = Frame(window)
frame_task.pack()

# To hold items in a listbox
listbox_task = Listbox(frame_task, bg="black", fg="white", height=15, width=50, font="Helvetica")
listbox_task.pack(side=LEFT)

# Scrollbar
scrollbar_task = Scrollbar(frame_task)
scrollbar_task.pack(side=RIGHT, fill=Y)
listbox_task.config(yscrollcommand=scrollbar_task.set)
scrollbar_task.config(command=listbox_task.yview)

# Entry widget to input tasks
task_entry = Entry(window, width=50)
task_entry.pack(pady=5)

# Buttons
entry_button = Button(window, text="Add task", width=50, command=entertask)
entry_button.pack(pady=3)

delete_button = Button(window, text="Delete selected task", width=50, command=deletetask)
delete_button.pack(pady=3)

mark_button = Button(window, text="Mark as completed", width=50, command=markcompleted)
mark_button.pack(pady=3)

window.mainloop()
