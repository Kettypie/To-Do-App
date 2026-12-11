# Do It! – To-Do App

A desktop To-Do List application built with **Python, PyQt5, and SQLite3**.

Do It! is designed to make everyday task management simple. Create tasks, track your progress, edit existing tasks, and customize the application's appearance — all through a graphical interface.

## ✨ Features

### 📝 Task Management
- **Add Tasks** – Create new tasks quickly.
- **Edit Tasks** – Modify existing tasks.
- **Delete Tasks** – Remove tasks with a confirmation dialog.
- **Duplicate Detection** – Get notified when adding an existing task.
- **Mark as Done** – Mark completed tasks with a strikethrough effect.
- **Undo Tasks** – Restore completed tasks to unfinished.

### 💾 Data Persistence
- **SQLite3 Database** – Store tasks in a local SQLite database.
- **Automatic Saving** – Keep task data saved between application sessions.
- **Task Status Persistence** – Preserve completion status after restarting the application.

### 🎨 User Interface
- **Dark & Light Themes** – Switch between different appearance modes.
- **Persistent Theme Settings** – Remember your preferred theme.
- **Scrollable Task List** – Manage multiple tasks easily.
- **Task Counter** – Keep track of unfinished tasks.
- **Keyboard Support** – Press `Enter` to add a task.
- **Custom Styling** – Interface customized using Qt Style Sheets (QSS).

## 🛠️ Built With

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyQt5 | Graphical user interface |
| SQLite3 | Local database and persistent storage |
| QSS | Interface styling |

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Kettypie/To-Do-App.git
```

### 2. Navigate to the project directory

```bash
cd To-Do-App
```

### 3. Install dependencies

```bash
pip install PyQt5
```

SQLite3 is included with standard Python installations, so no separate installation is required.

### 4. Run the application

```bash
python "To do app.py"
```

## 📖 How to Use

1. Launch the application.
2. Enter a task in the input field.
3. Click **ADD** or press `Enter`.
4. Use the available task controls to edit, complete, undo, or delete tasks.
5. Switch between dark and light themes to customize the interface.

Your tasks and saved preferences persist between application sessions.

## 📂 Project Structure

```text
To-Do-App/
│
├── To do app.py
├── themes.py
├── .gitignore
└── README.md
```

**Note:** The SQLite database file (`app_data.db`) is generated locally by the application when needed.

## 📚 What I Learned

This project helped me explore Python beyond basic scripting and practice building a complete desktop application.

Some of the concepts I worked with:

- Object-Oriented Programming (OOP)
- PyQt5 widgets, layouts, and custom classes
- Signals and slots
- SQLite3 database operations
- CRUD operations (Create, Read, Update, Delete)
- Persistent data storage
- Managing application settings
- Custom themes using QSS
- Event handling and confirmation dialogs
- Organizing code into multiple Python modules

## 🔮 Future Improvements

- Add task deadlines and priorities.
- Improve task organization and filtering.
- Introduce additional customization options.

## 👨‍💻 Author

**Kettypie**

GitHub: [@Kettypie](https://github.com/Kettypie)

---

*Built as a personal project while learning Python, GUI development, and database management.*