import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import json
import os

SAVE_FILE = "todo_data.json"


class StickyTodo:
    def __init__(self, root):
        self.root = root
        self.root.title("My Cozy Todo")
        self.root.geometry("380x480")
        self.root.attributes("-topmost", True)
        self.root.configure(bg="#e8f5e9")  # soft green
        self.root.resizable(True, True)

        self.tasks = []
        self.build_ui()
        self.load_tasks()

    def build_ui(self):
        date_text = datetime.now().strftime("%A, %d %B %Y")
        self.date_label = tk.Label(
            self.root,
            text=date_text,
            font=("Segoe UI", 11, "bold"),
            bg="#e8f5e9",
            fg="#2e7d32"
        )
        self.date_label.pack(anchor="w", padx=14, pady=(12, 4))

        title_label = tk.Label(
            self.root,
            text="🌿 Today's Work",
            font=("Segoe UI", 15, "bold"),
            bg="#e8f5e9",
            fg="#1b5e20"
        )
        title_label.pack(anchor="w", padx=14, pady=(0, 10))

        self.task_entry = tk.Entry(
            self.root,
            font=("Segoe UI", 12),
            relief="flat",
            bg="#ffffff",
            fg="#1b5e20",
            insertbackground="#1b5e20"
        )
        self.task_entry.pack(fill="x", padx=14, pady=(0, 12), ipady=8)
        self.task_entry.bind("<Return>", lambda e: self.add_task())

        self.task_frame = tk.Frame(self.root, bg="#e8f5e9")
        self.task_frame.pack(fill="both", expand=True, padx=14, pady=10)

    def add_task(self):
        text = self.task_entry.get().strip()
        if not text:
            messagebox.showinfo("Oops 💚", "Write your task first ✍️")
            return
        self.tasks.append({"text": text, "done": False})
        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()
        self.save_tasks()

    def toggle_task(self, index):
        self.tasks[index]["done"] = not self.tasks[index]["done"]
        self.refresh_tasks()
        self.save_tasks()
        if self.tasks[index]["done"]:
            messagebox.showinfo("Yay ✨", "Task completed beautifully 💚")

    def refresh_tasks(self):
        for widget in self.task_frame.winfo_children():
            widget.destroy()

        for i, task in enumerate(self.tasks):
            card = tk.Frame(self.task_frame, bg="#ffffff", bd=0)
            card.pack(fill="x", pady=5)

            task_font = ("Segoe UI", 11, "overstrike") if task["done"] else ("Segoe UI", 11)

            label = tk.Label(
                card,
                text="• " + task["text"],
                font=task_font,
                bg="#ffffff",
                fg="#2e7d32",
                anchor="w",
                cursor="hand2",
                padx=10,
                pady=10
            )
            label.pack(fill="x")
            label.bind("<Button-1>", lambda e, idx=i: self.toggle_task(idx))

    def save_tasks(self):
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f)

    def load_tasks(self):
        if os.path.exists(SAVE_FILE):
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                self.tasks = json.load(f)
            self.refresh_tasks()


if __name__ == "__main__":
    root = tk.Tk()
    app = StickyTodo(root)
    root.mainloop()