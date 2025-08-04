import tkinter as tk
from tkinter import messagebox

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x500")
        self.root.resizable(False, False)

        self.tasks = []

        self.create_widgets()

    def create_widgets(self):
        # Title Label
        tk.Label(self.root, text="My To-Do List", font=("Helvetica", 18, "bold")).pack(pady=10)

        # Entry Field
        self.task_entry = tk.Entry(self.root, font=("Helvetica", 14))
        self.task_entry.pack(padx=20, pady=10, fill=tk.X)

        # Buttons Frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Add Task", width=12, command=self.add_task).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Mark Completed", width=12, command=self.mark_completed).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Delete Task", width=12, command=self.delete_task).grid(row=0, column=2, padx=5)

        # Listbox with Scrollbar
        list_frame = tk.Frame(self.root)
        list_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        self.scrollbar = tk.Scrollbar(list_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(
            list_frame,
            font=("Helvetica", 12),
            height=15,
            yscrollcommand=self.scrollbar.set,
            selectmode=tk.SINGLE,
        )
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.config(command=self.listbox.yview)

    def add_task(self):
        task = self.task_entry.get().strip()
        if not task:
            messagebox.showwarning("Input Error", "Please enter a task.")
            return
        self.tasks.append(task)
        self.update_listbox()
        self.task_entry.delete(0, tk.END)

    def mark_completed(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showinfo("Selection Error", "Please select a task to mark as completed.")
            return
        index = selected[0]
        task = self.tasks[index]
        if not task.startswith("[✓] "):
            self.tasks[index] = "[✓] " + task
            self.update_listbox()

    def delete_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showinfo("Selection Error", "Please select a task to delete.")
            return
        index = selected[0]
        del self.tasks[index]
        self.update_listbox()

    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, task)

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
