from datetime import date, datetime
from flask_sqlalchemy import SQLAlchemy

# Initialize the SQLAlchemy database object (connected to app in app.py)
db = SQLAlchemy()


class Task(db.Model):
    """Database model representing a single to-do task."""

    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    due_date = db.Column(db.Date, nullable=True)
    priority = db.Column(db.String(20), nullable=False, default="Medium")
    completed = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    @property
    def is_overdue(self):
        """Return True if the task is still pending and past its due date."""
        if self.completed or self.due_date is None:
            return False
        return self.due_date < date.today()

    def __repr__(self):
        return f"<Task {self.id}: {self.title}>"
