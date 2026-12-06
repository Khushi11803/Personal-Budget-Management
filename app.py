
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "budget-demo-key"

def get_db():
    connection = sqlite3.connect("budget.db")
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                kind TEXT NOT NULL
            )
        """)
        db.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                id INTEGER PRIMARY KEY,
                monthly_budget REAL NOT NULL DEFAULT 0
            )
        """)
        db.execute(
            "INSERT OR IGNORE INTO settings VALUES (1, 0)"
        )

@app.route("/", methods=["GET", "POST"])
def index():
    with get_db() as db:

        if request.method == "POST":
            action = request.form.get("action")

            if action == "budget":
                budget = float(request.form["monthly_budget"])
                db.execute(
                    "UPDATE settings SET monthly_budget=? WHERE id=1",
                    (budget,)
                )
                flash("Budget updated successfully!")

            elif action == "transaction":
                title = request.form["title"]
                amount = float(request.form["amount"])
                kind = request.form["kind"]

                db.execute(
                    "INSERT INTO transactions (title, amount, kind) VALUES (?, ?, ?)",
                    (title, amount, kind)
                )
                flash("Transaction added successfully!")

            return redirect(url_for("index"))

        budget = db.execute(
            "SELECT monthly_budget FROM settings WHERE id=1"
        ).fetchone()["monthly_budget"]

        transactions = db.execute(
            "SELECT * FROM transactions ORDER BY id DESC"
        ).fetchall()

        income = db.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE kind='Income'"
        ).fetchone()[0]

        expenses = db.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM transactions WHERE kind='Expense'"
        ).fetchone()[0]

        return render_template(
            "index.html",
            budget=budget,
            income=income,
            expenses=expenses,
            balance=income-expenses,
            remaining=budget-expenses,
            transactions=transactions
        )

@app.route("/delete/<int:transaction_id>", methods=["POST"])
def delete_transaction(transaction_id):
    with get_db() as db:
        db.execute(
            "DELETE FROM transactions WHERE id=?",
            (transaction_id,)
        )
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
