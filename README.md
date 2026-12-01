
# 🎓 Campus Lost & Found Management System

A simple desktop-based **Campus Lost & Found Management System** developed using **Python, Tkinter, and SQLite**. This application helps campus administrators record, manage, search, update, and track items reported as lost or found within the campus.

The application provides a graphical user interface (GUI) for managing item records and stores all information locally using an SQLite database.

---

## 📌 Project Overview

The main program file is `Lost_Item_found.py`.

When the application starts, it automatically creates or connects to a local SQLite database named `lost_found.db` and opens the **Campus Lost & Found Management** window.

### ✨ Features

- **Add Items:** Register items with ID, name, category, location, reported date, and status.
- **Automatic ID Generation:** Generate the next available item ID automatically, starting from `101`.
- **Search Items:** Find existing records using their unique numeric Item ID.
- **Update Records:** Modify saved item details and their current status.
- **Delete Records:** Permanently remove an item record using its ID.
- **View Records:** Display items in separate Pending, Resolved, and Complete Entries tabs.
- **Form Validation:** Validate required fields, numeric IDs, and date formats.
- **Local Database:** Store records using SQLite for persistent data storage.

---

## 🖥️ Application Interface

The application window is titled **Campus Lost & Found Management** and contains four main tabs.

| Tab | Description |
|---|---|
| Manage Items | Add, search, update, and delete item records. |
| Pending | Display items whose status is `Pending`. |
| Resolved | Display items whose status is `Resolved`. |
| Complete Entries | Display all saved records regardless of status. |

### 📝 Manage Items Form

The Manage Items tab contains the following fields:

| Field | Description |
|---|---|
| Item ID | Unique numeric identifier for each item. |
| Item Name | Name or short description of the item. |
| Category | Category of the reported item. |
| Location Found | Location where the item was found or reported. |
| Date Reported | Date of reporting in `YYYY-MM-DD` format. |
| Status | Current status: `Pending` or `Resolved`. |

**Available Categories:**
- Electronics
- ID Card
- Books
- Keys
- Bag
- Clothing
- Other

**Available Status Options:**
- Pending
- Resolved

---

## 🔘 Application Buttons and Their Functions

| Button | Function |
|---|---|
| Auto ID | Generates the next available Item ID based on the maximum ID in the database. |
| Add Item | Validates and inserts a new item record into the database. |
| Search ID | Searches for an existing item using its numeric ID. |
| Update Item | Updates the details of an existing item record. |
| Delete Item | Permanently deletes the record matching the entered ID. |
| Display All | Refreshes the records and switches to the Complete Entries tab. |
| Clear | Resets the form and restores the default date and Pending status. |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Tkinter | Creating the graphical user interface |
| tkinter.ttk | GUI widgets and tab management |
| SQLite | Local database management |
| sqlite3 | Connecting Python with SQLite |
| datetime | Date handling and validation |

### Requirements

- Python 3 installed on your system.
- Tkinter support.
- SQLite (included with Python through the `sqlite3` module).

**Note:** No third-party Python packages are required.

---

## 📂 Project Structure

```text
Campus-Lost-and-Found/
│
├── Lost_Item_found.py    # Main application file
├── lost_found.db         # SQLite database (created automatically)
└── README.md             # Project documentation
```

---

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Campus-Lost-and-Found.git
```

### 2. Navigate to the Project Directory

**Windows PowerShell:**

```powershell
cd Campus-Lost-and-Found
```

### 3. Run the Application

**Windows PowerShell:**

```powershell
python Lost_Item_found.py
```

If the `python` command is unavailable, try:

```powershell
py Lost_Item_found.py
```

**macOS / Linux:**

```bash
python3 Lost_Item_found.py
```

The application window will open automatically.

The SQLite database file `lost_found.db` will be created automatically if it does not already exist.

---

## 📖 How to Use the Application

### 1. Add a New Item

1. Open the **Manage Items** tab.
2. Click **Auto ID** to generate an item ID, or enter an ID manually.
3. Enter the item name and location.
4. Select an appropriate category.
5. Enter the reported date in `YYYY-MM-DD` format.
6. Select the item status (`Pending` or `Resolved`).
7. Click **Add Item**.

A success message will appear when the record is inserted successfully. The form will be cleared and the records will refresh automatically.

**Note:** Duplicate Item IDs are not allowed.

### 2. Search for an Item

1. Enter the numeric Item ID.
2. Click **Search ID**.
3. If the record exists, its details will automatically appear in the form.

The search functionality works using Item ID only.

### 3. Update an Existing Item

1. Search for the item using its ID.
2. Modify the required information.
3. Ensure all mandatory fields are completed.
4. Click **Update Item**.

The application updates the existing database record. If the entered ID does not exist, an error message will be displayed.

### 4. Mark an Item as Resolved

1. Search for the required item.
2. Change its status from `Pending` to `Resolved`.
3. Click **Update Item**.

The item will move from the Pending tab to the Resolved tab. It will remain visible in Complete Entries.

### 5. View All Records

- Open the **Pending** tab to view pending items.
- Open the **Resolved** tab to view resolved items.
- Open the **Complete Entries** tab to view all saved records.
- Alternatively, click **Display All** to refresh and open Complete Entries.

### 6. Delete an Item

1. Enter the numeric Item ID.
2. Click **Delete Item**.
3. Confirm the deletion if prompted.

The matching record will be permanently removed from the SQLite database.

**Important:** The current application does not maintain a separate return history or archive for deleted records.

---

## ✅ Input Validation

The application performs basic input validation to maintain data consistency.

- Item ID must be numeric.
- Item Name cannot be empty.
- Category must be selected from the available options.
- Location Found cannot be empty.
- Date must follow the `YYYY-MM-DD` format.
- Status must be either `Pending` or `Resolved`.
- Duplicate Item IDs are not accepted.
- Updating or deleting a non-existing ID displays an appropriate error message.

---

## 💾 Database Information

The application uses **SQLite** for local data storage.

- Database Name: `lost_found.db`
- Database Type: SQLite
- Storage: Local project directory
- Database Creation: Automatic on application startup

All saved records remain available even after closing and reopening the application.

---

## 👨‍💻 Author

**Ankit Kumhar**

---

## 📄 License

This project is developed for educational purposes as a Python desktop application.
