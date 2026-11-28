import os
from datetime import date, datetime
from flask import Flask, flash, redirect, render_template, request, url_for
from models import Task, db

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(BASE_DIR, "database.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")

db.init_app(app)

VALID_PRIORITIES = ("Low", "Medium", "High")


def parse_task_form(form):
    """Validate and parse task form inputs. Returns (data_dict, error_message)."""
    title = form.get("title", "").strip()
    description = form.get("description", "").strip()
    due_date_str = form.get("due_date", "").strip()
    priority = form.get("priority", "Medium").strip()

    if not title:
        return None, "Task title is required."
    if len(title) > 150:
        return None, "Task title must be 150 characters or fewer."
    if priority not in VALID_PRIORITIES:
        return None, "Please select a valid priority (Low, Medium, or High)."

    due_date = None
    if due_date_str:
        try:
            due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
        except ValueError:
            return None, "Invalid due date format. Please use YYYY-MM-DD."

    return {
        "title": title,
        "description": description or None,
        "due_date": due_date,
        "priority": priority,
    }, None


@app.route("/")
def index():
    """Display the dashboard with task statistics, search, filters, and task list."""
    search = request.args.get("search", "").strip()
    status = request.args.get("status", "all").strip().lower()
    priority = request.args.get("priority", "all").strip()

    query = Task.query

    if search:
        query = query.filter(Task.title.ilike(f"%{search}%"))

    if status == "pending":
        query = query.filter(Task.completed.is_(False))
    elif status == "completed":
        query = query.filter(Task.completed.is_(True))
    elif status == "overdue":
        query = query.filter(Task.completed.is_(False), Task.due_date < date.today())

    if priority in VALID_PRIORITIES:
        query = query.filter(Task.priority == priority)

    tasks = query.order_by(
        Task.completed.asc(),
        Task.due_date.is_(None),
        Task.due_date.asc(),
        Task.created_at.desc(),
    ).all()

    # Dashboard statistics across all tasks
    today = date.today()
    total_tasks = Task.query.count()
    completed_tasks = Task.query.filter(Task.completed.is_(True)).count()
    pending_tasks = total_tasks - completed_tasks
    overdue_tasks = Task.query.filter(
        Task.completed.is_(False),
        Task.due_date < today,
    ).count()

    stats = {
        "total": total_tasks,
        "completed": completed_tasks,
        "pending": pending_tasks,
        "overdue": overdue_tasks,
    }

    return render_template(
        "index.html",
        tasks=tasks,
        stats=stats,
        search=search,
        status=status,
        priority=priority,
    )


@app.route("/add", methods=["GET", "POST"])
def add_task():
    """Handle displaying the Add Task form and creating a new task."""
    if request.method == "POST":
        data, error = parse_task_form(request.form)
        if error:
            flash(error, "danger")
            return render_template("add_task.html", form_data=request.form), 400

        new_task = Task(
            title=data["title"],
            description=data["description"],
            due_date=data["due_date"],
            priority=data["priority"],
        )
        db.session.add(new_task)
        db.session.commit()
        flash("Task added successfully!", "success")
        return redirect(url_for("index"))

    return render_template("add_task.html", form_data={})


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):
    """Handle displaying the Edit Task form and updating an existing task."""
    task = db.get_or_404(Task, task_id)

    if request.method == "POST":
        data, error = parse_task_form(request.form)
        if error:
            flash(error, "danger")
            return render_template("edit_task.html", task=task, form_data=request.form), 400

        task.title = data["title"]
        task.description = data["description"]
        task.due_date = data["due_date"]
        task.priority = data["priority"]
        db.session.commit()
        flash("Task updated successfully!", "success")
        return redirect(url_for("index"))

    return render_template("edit_task.html", task=task, form_data=None)


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    """Toggle a task's status between Completed and Pending."""
    task = db.get_or_404(Task, task_id)
    task.completed = not task.completed
    db.session.commit()

    if task.completed:
        flash(f'"{task.title}" marked as completed!', "success")
    else:
        flash(f'"{task.title}" marked as pending.', "info")

    return redirect(request.referrer or url_for("index"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    """Delete an existing task from the database."""
    task = db.get_or_404(Task, task_id)
    title = task.title
    db.session.delete(task)
    db.session.commit()
    flash(f'Task "{title}" deleted.', "warning")
    return redirect(request.referrer or url_for("index"))


@app.errorhandler(404)
def not_found(error):
    """Handle missing tasks or unknown routes gracefully."""
    flash("The requested task or page was not found.", "danger")
    return redirect(url_for("index"))


# Ensure database tables exist when the app starts
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
