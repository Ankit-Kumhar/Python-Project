import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

DB_NAME = "lost_found.db"


# ---------------- OOP MODEL ----------------
class LostItem:
    def __init__(self, item_id, name, category, location, date_reported, status="Pending"):
        self.item_id = item_id
        self.name = name
        self.category = category
        self.location = location
        self.date_reported = date_reported
        self.status = status


# ---------------- DATABASE LAYER ----------------
def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            item_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            location TEXT NOT NULL,
            date_reported TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def get_next_id():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT MAX(item_id) FROM items")
    max_id = cursor.fetchone()[0]
    conn.close()
    return 101 if max_id is None else max_id + 1


def add_item_db(item):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO items VALUES (?, ?, ?, ?, ?, ?)",
            (item.item_id, item.name, item.category, item.location, item.date_reported, item.status),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def search_item_db(item_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items WHERE item_id = ?", (item_id,))
    row = cursor.fetchone()
    conn.close()
    return row


def update_item_db(item):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """UPDATE items
           SET name = ?, category = ?, location = ?, date_reported = ?, status = ?
           WHERE item_id = ?""",
        (item.name, item.category, item.location, item.date_reported, item.status, item.item_id),
    )
    updated = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return updated


def delete_item_db(item_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM items WHERE item_id = ?", (item_id,))
    deleted = cursor.rowcount > 0
    conn.commit()
    conn.close()
    return deleted


def fetch_items_db(status=None):
    conn = get_connection()
    cursor = conn.cursor()
    if status:
        cursor.execute("SELECT * FROM items WHERE status = ? ORDER BY item_id", (status,))
    else:
        cursor.execute("SELECT * FROM items ORDER BY item_id")
    rows = cursor.fetchall()
    conn.close()
    return rows


# ---------------- GUI ACTIONS ----------------
def validate_fields(require_id=False):
    raw_id = entry_id.get().strip()
    name = entry_name.get().strip()
    category = category_box.get().strip()
    location = entry_location.get().strip()
    date_str = entry_date.get().strip()
    status = status_box.get().strip()

    if require_id and raw_id == "":
        messagebox.showerror("Error", "Please enter an Item ID")
        return None
    if raw_id != "" and not raw_id.isdigit():
        messagebox.showerror("Error", "Item ID must be numeric")
        return None
    if not all([name, category, location, date_str, status]):
        messagebox.showerror("Error", "Please fill all fields")
        return None
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Error", "Date must be in YYYY-MM-DD format")
        return None

    item_id = int(raw_id) if raw_id else get_next_id()
    return LostItem(item_id, name, category, location, date_str, status)


def auto_generate_id():
    entry_id.delete(0, tk.END)
    entry_id.insert(0, str(get_next_id()))


def add_item():
    item = validate_fields(require_id=False)
    if not item:
        return
    if add_item_db(item):
        messagebox.showinfo("Success", f"Item added successfully (ID: {item.item_id})")
        clear_fields()
        refresh_tables()
    else:
        messagebox.showerror("Error", "Item ID already exists")


def search_item():
    raw_id = entry_id.get().strip()
    if not raw_id.isdigit():
        messagebox.showerror("Error", "Enter a valid numeric Item ID to search")
        return
    row = search_item_db(int(raw_id))
    if not row:
        messagebox.showerror("Error", "Item not found")
        return

    entry_name.delete(0, tk.END)
    entry_name.insert(0, row[1])
    category_box.set(row[2])
    entry_location.delete(0, tk.END)
    entry_location.insert(0, row[3])
    entry_date.delete(0, tk.END)
    entry_date.insert(0, row[4])
    status_box.set(row[5])
    messagebox.showinfo("Found", f"Loaded item: {row[1]} ({row[5]})")


def update_item():
    item = validate_fields(require_id=True)
    if not item:
        return
    if update_item_db(item):
        messagebox.showinfo("Success", "Item updated successfully")
        clear_fields()
        refresh_tables()
    else:
        messagebox.showerror("Error", "Item ID not found")


def delete_item():
    raw_id = entry_id.get().strip()
    if not raw_id.isdigit():
        messagebox.showerror("Error", "Enter a valid numeric Item ID to delete")
        return
    if delete_item_db(int(raw_id)):
        messagebox.showinfo("Success", "Item deleted (returned to owner)")
        clear_fields()
        refresh_tables()
    else:
        messagebox.showerror("Error", "Item ID not found")


def display_all():
    refresh_tables()
    notebook.select(tab_all)


def clear_fields():
    entry_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    category_box.set("")
    entry_location.delete(0, tk.END)
    entry_date.delete(0, tk.END)
    entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
    status_box.set("Pending")


def refresh_tables():
    for tree, status in [(tree_pending, "Pending"), (tree_resolved, "Resolved"), (tree_all, None)]:
        tree.delete(*tree.get_children())
        for row in fetch_items_db(status):
            tree.insert("", tk.END, values=row)


def make_table(parent):
    cols = ("ID", "Item Name", "Category", "Location", "Date", "Status")
    tree = ttk.Treeview(parent, columns=cols, show="headings", height=15)
    widths = [60, 150, 110, 140, 100, 90]
    for col, w in zip(cols, widths):
        tree.heading(col, text=col)
        tree.column(col, width=w, anchor="center")
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    return tree


# ---------------- GUI DESIGN ----------------
create_tables()

root = tk.Tk()
root.title("Campus Lost & Found Management")
root.geometry("720x460")

tk.Label(root, text="CAMPUS LOST & FOUND", font=("Arial", 18, "bold")).pack(pady=10)

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=10, pady=5)

# 4 Pages: Manage Form + Pending + Resolved + Complete Entries
tab_form = tk.Frame(notebook)
tab_pending = tk.Frame(notebook)
tab_resolved = tk.Frame(notebook)
tab_all = tk.Frame(notebook)

notebook.add(tab_form, text="Manage Items")
notebook.add(tab_pending, text="Pending")
notebook.add(tab_resolved, text="Resolved")
notebook.add(tab_all, text="Complete Entries")

# Input Form
form = tk.Frame(tab_form)
form.pack(pady=12)

tk.Label(form, text="Item ID").grid(row=0, column=0, padx=8, pady=6, sticky="e")
entry_id = tk.Entry(form, width=22)
entry_id.grid(row=0, column=1)
tk.Button(form, text="Auto ID", command=auto_generate_id).grid(row=0, column=2, padx=6)

tk.Label(form, text="Item Name").grid(row=1, column=0, padx=8, pady=6, sticky="e")
entry_name = tk.Entry(form, width=22)
entry_name.grid(row=1, column=1)

tk.Label(form, text="Category").grid(row=2, column=0, padx=8, pady=6, sticky="e")
category_box = ttk.Combobox(
    form,
    values=["Electronics", "ID Card", "Books", "Keys", "Bag", "Clothing", "Other"],
    state="readonly",
    width=19,
)
category_box.grid(row=2, column=1)

tk.Label(form, text="Location Found").grid(row=3, column=0, padx=8, pady=6, sticky="e")
entry_location = tk.Entry(form, width=22)
entry_location.grid(row=3, column=1)

tk.Label(form, text="Date Reported").grid(row=4, column=0, padx=8, pady=6, sticky="e")
entry_date = tk.Entry(form, width=22)
entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))
entry_date.grid(row=4, column=1)

tk.Label(form, text="Status").grid(row=5, column=0, padx=8, pady=6, sticky="e")
status_box = ttk.Combobox(form, values=["Pending", "Resolved"], state="readonly", width=19)
status_box.set("Pending")
status_box.grid(row=5, column=1)

# Buttons
btns = tk.Frame(tab_form)
btns.pack(pady=12)

tk.Button(btns, text="Add Item", width=13, command=add_item).grid(row=0, column=0, padx=5, pady=5)
tk.Button(btns, text="Search ID", width=13, command=search_item).grid(row=0, column=1, padx=5, pady=5)
tk.Button(btns, text="Update Item", width=13, command=update_item).grid(row=0, column=2, padx=5, pady=5)
tk.Button(btns, text="Delete Item", width=13, command=delete_item).grid(row=1, column=0, padx=5, pady=5)
tk.Button(btns, text="Display All", width=13, command=display_all).grid(row=1, column=1, padx=5, pady=5)
tk.Button(btns, text="Clear", width=13, command=clear_fields).grid(row=1, column=2, padx=5, pady=5)

# Data Pages
tree_pending = make_table(tab_pending)
tree_resolved = make_table(tab_resolved)
tree_all = make_table(tab_all)

refresh_tables()
root.mainloop()