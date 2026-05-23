from fastmcp import FastMCP
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")

mcp = FastMCP(name="Expense Tracker")

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    amount REAL NOT NULL,
                    category TEXT NOT NULL,
                    subcategory TEXT NOT NULL,
                    note TEXT DEFAULT ''
            )
        """)

init_db()

@mcp.tool()
def add_expense(date: str, amount: float, category: str, subcategory: str, note: str = "") -> None:
    """Add a new expense to the database."""
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO expenses (date, amount, category, subcategory, note)
            VALUES (?, ?, ?, ?, ?)
        """, (date, amount, category, subcategory, note))

@mcp.tool()
def list_expenses() -> list[dict]:
    """List all expenses in the database."""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("SELECT date, amount, category, subcategory, note FROM expenses")
        return [dict(zip(["date", "amount", "category", "subcategory", "note"], row)) for row in cursor.fetchall()]
    
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)

# fastmcp cloud
# convert fastapi app into fastmcp app