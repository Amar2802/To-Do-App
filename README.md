# TaskFlow – Task Manager To-Do Web Application

A clean, responsive **Task Manager (To-Do) Web Application** built with **Python, Flask, SQLite, Flask-SQLAlchemy, and Bootstrap 5**. Designed as a beginner-to-intermediate full-stack project for a Python Web Developer Internship.

---

## Features

- **Add Tasks:** Create tasks with a title, optional description, due date, and priority (`Low`, `Medium`, `High`).
- **View & Dashboard:** Organized dashboard displaying Total, Pending, Completed, and Overdue task counts.
- **Edit Tasks:** Update task details, priority, and due date.
- **Complete / Pending Toggle:** Mark tasks as completed or revert them to pending with clear visual distinction.
- **Delete Tasks:** Remove tasks with a JavaScript confirmation prompt.
- **Search & Filter:** Search tasks by title and filter by status (`All`, `Pending`, `Completed`, `Overdue`) or priority (`Low`, `Medium`, `High`).
- **Flash Notifications & Validation:** User-friendly success, warning, and error messages for all actions.
- **Persistent Storage:** All tasks are saved in a local SQLite database (`database.db`).

---

## Technology Stack

- **Backend:** Python 3, Flask, Flask-SQLAlchemy
- **Database:** SQLite
- **Frontend:** HTML5, CSS3, Bootstrap 5, Bootstrap Icons, Vanilla JavaScript
- **Templating:** Jinja2

---

## Project Structure

```text
todo_app/
│
├── app.py                  # Flask application & routes
├── models.py               # SQLAlchemy Task model
├── requirements.txt        # Python dependencies
├── database.db             # SQLite database (auto-created on first run)
├── .gitignore              # Git ignored files (venv, database.db, __pycache__)
│
├── templates/
│   ├── base.html           # Shared layout with responsive sidebar & navbar
│   ├── index.html          # Main dashboard, stats cards, filters & task list
│   ├── add_task.html       # Add task form
│   └── edit_task.html      # Edit task form
│
├── static/
│   ├── css/
│   │   └── style.css       # Custom styling & priority badge colors
│   └── js/
│       └── script.js       # Delete confirmation & auto-dismissing alerts
│
└── README.md               # Project documentation
```

---

## Installation & Setup

1. **Clone the repository** (or open the project folder):
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Create a virtual environment:**
   ```powershell
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Run the application:**
   ```powershell
   python app.py
   ```

6. **Open in browser:**
   Visit `http://127.0.0.1:5000`

---

## Screenshots

> Add screenshots of your running application to a `screenshots/` folder and update the links below before pushing to GitHub.

- **Dashboard View:** `![Dashboard](screenshots/dashboard.png)`
- **Add Task Form:** `![Add Task](screenshots/add_task.png)`
- **Mobile Responsive View:** `![Mobile View](screenshots/mobile.png)`

---

## Uploading to GitHub

Run the following commands in your project root to push this project to GitHub:

```bash
git init
git add .
git commit -m "Initial commit: TaskFlow Flask To-Do web application"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo-name>.git
git push -u origin main
```
