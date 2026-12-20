import tkinter as tk
from tkinter import ttk, messagebox

from todo_core import storage


class TodoApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Todo App")
        self.geometry("560x420")

        # Invoer
        top = ttk.Frame(self, padding=10)
        top.pack(fill="x")

        ttk.Label(top, text="Taak:").grid(row=0, column=0, sticky="w")
        self.title_var = tk.StringVar()
        title_entry = ttk.Entry(top, textvariable=self.title_var, width=34)
        title_entry.grid(row=0, column=1, padx=5)
        title_entry.bind("<Return>", lambda e: self.add_task())

        ttk.Label(top, text="Deadline:").grid(row=0, column=2, sticky="w")
        self.due_var = tk.StringVar()
        ttk.Entry(top, textvariable=self.due_var, width=12).grid(row=0, column=3, padx=5)

        ttk.Button(top, text="Toevoegen", command=self.add_task).grid(row=0, column=4)

        # Filter
        filt = ttk.Frame(self, padding=(10, 0))
        filt.pack(fill="x")
        self.filter_var = tk.StringVar(value="all")
        for text, value in [("Alle", "all"), ("Open", "open"), ("Klaar", "done")]:
            ttk.Radiobutton(
                filt, text=text, value=value, variable=self.filter_var,
                command=self.refresh,
            ).pack(side="left", padx=5)

        # Lijst
        columns = ("status", "title", "due")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", selectmode="browse")
        self.tree.heading("status", text="Status")
        self.tree.heading("title", text="Taak")
        self.tree.heading("due", text="Deadline")
        self.tree.column("status", width=70, anchor="center")
        self.tree.column("title", width=320)
        self.tree.column("due", width=100, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)
        self.tree.bind("<Double-1>", lambda e: self.toggle_task())

        # Knoppen
        bottom = ttk.Frame(self, padding=(10, 0, 10, 10))
        bottom.pack(fill="x")
        ttk.Button(bottom, text="Afvinken / terugzetten", command=self.toggle_task).pack(side="left")
        ttk.Button(bottom, text="Verwijderen", command=self.delete_task).pack(side="left", padx=5)

        self.refresh()

    def refresh(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for t in storage.list_tasks(self.filter_var.get()):
            status = "✔" if t.done else "○"
            self.tree.insert("", "end", iid=str(t.id), values=(status, t.title, t.due_date or ""))

    def add_task(self):
        title = self.title_var.get().strip()
        if not title:
            messagebox.showwarning("Leeg", "Vul een taak in.")
            return
        storage.add_task(title, self.due_var.get().strip() or None)
        self.title_var.set("")
        self.due_var.set("")
        self.refresh()

    def _selected_id(self):
        sel = self.tree.selection()
        return int(sel[0]) if sel else None

    def toggle_task(self):
        task_id = self._selected_id()
        if task_id is None:
            return
        storage.toggle_task(task_id)
        self.refresh()

    def delete_task(self):
        task_id = self._selected_id()
        if task_id is None:
            return
        if messagebox.askyesno("Verwijderen", "Deze taak verwijderen?"):
            storage.delete_task(task_id)
            self.refresh()


if __name__ == "__main__":
    TodoApp().mainloop()
