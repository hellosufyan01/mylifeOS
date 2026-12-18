"""MyLife OS Phase 2: persistent local Flask application."""
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from flask import Flask, jsonify, render_template, request
from flask_sqlalchemy import SQLAlchemy

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)
app.config.update(SECRET_KEY="local-development-only", SQLALCHEMY_DATABASE_URI=f"sqlite:///{BASE_DIR / 'database.db'}", SQLALCHEMY_TRACK_MODIFICATIONS=False)
db = SQLAlchemy(app)

class Habit(db.Model):
    __tablename__ = "habits"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(60), nullable=False, default="Personal")
    habit_type = db.Column(db.String(12), nullable=False, default="positive")
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
    records = db.relationship("HabitRecord", backref="habit", cascade="all, delete-orphan", lazy=True)
class HabitRecord(db.Model):
    __tablename__ = "habit_records"
    id = db.Column(db.Integer, primary_key=True)
    habit_id = db.Column(db.Integer, db.ForeignKey("habits.id"), nullable=False)
    record_date = db.Column(db.Date, nullable=False, default=date.today)
    completed = db.Column(db.Boolean, nullable=False, default=False)
    __table_args__ = (db.UniqueConstraint("habit_id", "record_date", name="unique_habit_day"),)
class Task(db.Model):
    __tablename__ = "tasks"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    completed = db.Column(db.Boolean, nullable=False, default=False)
    priority = db.Column(db.String(20), nullable=False, default="normal")
    category = db.Column(db.String(60), nullable=False, default="Personal")
    due_date = db.Column(db.Date); created_at = db.Column(db.DateTime, nullable=False, default=datetime.now); completed_at = db.Column(db.DateTime)
class Goal(db.Model):
    __tablename__ = "goals"
    id = db.Column(db.Integer, primary_key=True); title = db.Column(db.String(150), nullable=False); description = db.Column(db.Text, default=""); category = db.Column(db.String(60), default="Personal"); start_date = db.Column(db.Date, default=date.today); target_date = db.Column(db.Date); priority = db.Column(db.String(20), default="normal"); progress = db.Column(db.Integer, default=0); status = db.Column(db.String(20), default="active")
class Expense(db.Model):
    __tablename__ = "expenses"
    id = db.Column(db.Integer, primary_key=True); description = db.Column(db.String(80), nullable=False); amount = db.Column(db.Numeric(12, 2), nullable=False); category = db.Column(db.String(60), default="General"); payment_method = db.Column(db.String(40), default="Cash"); transaction_date = db.Column(db.Date, nullable=False, default=date.today); notes = db.Column(db.Text, default=""); created_at = db.Column(db.DateTime, nullable=False, default=datetime.now)
class Income(db.Model):
    __tablename__ = "income"
    id = db.Column(db.Integer, primary_key=True); source = db.Column(db.String(100), nullable=False); amount = db.Column(db.Numeric(12,2), nullable=False); transaction_date = db.Column(db.Date, nullable=False, default=date.today); notes = db.Column(db.Text, default="")
# Tables for modules built in later phases. Creating them now preserves a consistent local schema.
class DailyActivity(db.Model):
    __tablename__ = "daily_activities"
    id = db.Column(db.Integer, primary_key=True); name = db.Column(db.String(120), nullable=False); category = db.Column(db.String(60)); start_time = db.Column(db.DateTime); end_time = db.Column(db.DateTime); notes = db.Column(db.Text); completed = db.Column(db.Boolean, default=False)
class Workout(db.Model):
    __tablename__ = "workouts"
    id = db.Column(db.Integer, primary_key=True); exercise_name = db.Column(db.String(120), nullable=False); duration_minutes = db.Column(db.Integer); category = db.Column(db.String(60)); workout_date = db.Column(db.Date, default=date.today); steps = db.Column(db.Integer); calories_burned = db.Column(db.Integer)
class Nutrition(db.Model):
    __tablename__ = "nutrition"
    id = db.Column(db.Integer, primary_key=True); record_date = db.Column(db.Date, nullable=False, default=date.today, unique=True); breakfast = db.Column(db.Text); lunch = db.Column(db.Text); dinner = db.Column(db.Text); snacks = db.Column(db.Text); water_ml = db.Column(db.Integer, default=0); protein_g = db.Column(db.Numeric(8,2), default=0); notes = db.Column(db.Text)
class StudySession(db.Model):
    __tablename__ = "study_sessions"
    id = db.Column(db.Integer, primary_key=True); subject = db.Column(db.String(100), nullable=False); topic = db.Column(db.String(150)); duration_minutes = db.Column(db.Integer, nullable=False); category = db.Column(db.String(60)); notes = db.Column(db.Text); completed = db.Column(db.Boolean, default=False); session_date = db.Column(db.Date, default=date.today)
class SleepRecord(db.Model):
    __tablename__ = "sleep_records"
    id = db.Column(db.Integer, primary_key=True); record_date = db.Column(db.Date, nullable=False, unique=True, default=date.today); bedtime = db.Column(db.DateTime); wake_time = db.Column(db.DateTime); duration_minutes = db.Column(db.Integer); notes = db.Column(db.Text)
class MoodRecord(db.Model):
    __tablename__ = "mood_records"
    id = db.Column(db.Integer, primary_key=True); record_date = db.Column(db.Date, nullable=False, unique=True, default=date.today); mood = db.Column(db.String(40)); rating = db.Column(db.Integer); stress_level = db.Column(db.Integer); energy_level = db.Column(db.Integer); notes = db.Column(db.Text)
class JournalEntry(db.Model):
    __tablename__ = "journal_entries"
    id = db.Column(db.Integer, primary_key=True); entry_date = db.Column(db.Date, nullable=False, default=date.today); body = db.Column(db.Text, nullable=False); created_at = db.Column(db.DateTime, default=datetime.now)

def habit_dict(habit):
    record = HabitRecord.query.filter_by(habit_id=habit.id, record_date=date.today()).first()
    return {"id": habit.id, "name": habit.name, "category": habit.category, "completed": bool(record and record.completed)}
def task_dict(task):
    return {"id": task.id, "title": task.title, "completed": task.completed, "created_at": task.created_at.strftime("%H:%M")}
def expense_dict(expense):
    return {"id": expense.id, "description": expense.description, "amount": float(expense.amount), "date": expense.transaction_date.isoformat()}
def dashboard_data():
    habit_rows = [habit_dict(habit) for habit in Habit.query.order_by(Habit.id).all()]
    task_rows = [task_dict(task) for task in Task.query.order_by(Task.completed, Task.created_at.desc()).all()]
    expenses = Expense.query.filter_by(transaction_date=date.today()).order_by(Expense.created_at.desc()).limit(5).all()
    complete_tasks, complete_habits = sum(item["completed"] for item in task_rows), sum(item["completed"] for item in habit_rows)
    total = len(task_rows) + len(habit_rows)
    spending = db.session.query(db.func.coalesce(db.func.sum(Expense.amount), 0)).filter_by(transaction_date=date.today()).scalar()
    return {"habits": habit_rows, "tasks": task_rows, "priorities": [item for item in task_rows if not item["completed"]][:4], "expenses": [expense_dict(item) for item in expenses], "stats": {"completed_tasks": complete_tasks, "total_tasks": len(task_rows), "completed_habits": complete_habits, "total_habits": len(habit_rows), "progress": round((complete_tasks + complete_habits) * 100 / total) if total else 0, "today_expenses": float(spending)}}
def seed_habits():
    if not Habit.query.count():
        db.session.add_all([Habit(name="Drink 8 glasses of water", category="Wellness"), Habit(name="Move for 30 minutes", category="Fitness"), Habit(name="Study Python", category="Learning")]); db.session.commit()

@app.get("/")
def dashboard(): return render_template("dashboard.html", **dashboard_data(), today=date.today())
@app.post("/api/habits/<int:habit_id>/toggle")
def toggle_habit(habit_id):
    habit = db.session.get(Habit, habit_id)
    if not habit: return jsonify(error="Habit not found."), 404
    record = HabitRecord.query.filter_by(habit_id=habit.id, record_date=date.today()).first()
    if record is None: record = HabitRecord(habit_id=habit.id, record_date=date.today(), completed=True); db.session.add(record)
    else: record.completed = not record.completed
    db.session.commit(); return jsonify(ok=True, completed=record.completed, stats=dashboard_data()["stats"])
@app.post("/api/tasks")
def create_task():
    title = str((request.get_json(silent=True) or {}).get("title", "")).strip()
    if not title or len(title) > 120: return jsonify(error="Enter a task title (up to 120 characters)."), 400
    db.session.add(Task(title=title)); db.session.commit(); return jsonify(ok=True, data=dashboard_data())
@app.post("/api/tasks/<int:task_id>/toggle")
def toggle_task(task_id):
    task = db.session.get(Task, task_id)
    if not task: return jsonify(error="Task not found."), 404
    task.completed = not task.completed; task.completed_at = datetime.now() if task.completed else None; db.session.commit(); return jsonify(ok=True, data=dashboard_data())
@app.post("/api/expenses")
def create_expense():
    payload = request.get_json(silent=True) or {}; description = str(payload.get("description", "")).strip()
    try: amount = Decimal(str(payload.get("amount", "0"))).quantize(Decimal("0.01"))
    except (InvalidOperation, ValueError): amount = Decimal("0")
    if not description or len(description) > 80 or amount <= 0: return jsonify(error="Add a description and a valid amount."), 400
    db.session.add(Expense(description=description, amount=amount)); db.session.commit(); return jsonify(ok=True, data=dashboard_data())

with app.app_context(): db.create_all(); seed_habits()
if __name__ == "__main__": app.run(host="0.0.0.0", port=5000, debug=True)
