import tkinter as tk
from tkinter import ttk, messagebox

import psycopg2
from tkcalendar import Calendar


def refresh():
    with connection, connection.cursor() as cursor:
        cursor.execute("SELECT id, title, deadline, status FROM portfolio_tasks ORDER BY deadline, id")
        table.delete(*table.get_children())
        for key, title, deadline, done in cursor:
            table.insert("", "end", iid=str(key), values=(title, deadline, "✓" if done else "–"))


def add():
    title = entry.get().strip()
    if not title:
        return
    with connection, connection.cursor() as cursor:
        cursor.execute("INSERT INTO portfolio_tasks(title, deadline) VALUES (%s, %s)",
                       (title, calendar.selection_get()))
    entry.delete(0, "end")
    refresh()


def change(delete=False):
    if not table.selection():
        return
    key = int(table.selection()[0])
    query = "UPDATE portfolio_tasks SET status = NOT status WHERE id = %s"
    if delete:
        if not messagebox.askyesno("Confirmare", "Ștergi sarcina selectată?"):
            return
        query = "DELETE FROM portfolio_tasks WHERE id = %s"
    with connection, connection.cursor() as cursor:
        cursor.execute(query, (key,))
    refresh()


connection = psycopg2.connect("")
with connection, connection.cursor() as cursor:
    cursor.execute("""CREATE TABLE IF NOT EXISTS portfolio_tasks (
        id SERIAL PRIMARY KEY, title TEXT NOT NULL, deadline DATE NOT NULL,
        status BOOLEAN NOT NULL DEFAULT FALSE)""")

window = tk.Tk()
window.title("Task Manager")
entry = ttk.Entry(window)
entry.pack(fill="x")
calendar = Calendar(window)
calendar.pack()
ttk.Button(window, text="Adaugă", command=add).pack()
table = ttk.Treeview(window, columns=("Titlu", "Termen", "Finalizat"), show="headings")
for column in table["columns"]:
    table.heading(column, text=column)
table.pack()
ttk.Button(window, text="Schimbă statusul", command=change).pack()
ttk.Button(window, text="Șterge", command=lambda: change(True)).pack()
refresh()
try:
    window.mainloop()
finally:
    connection.close()
