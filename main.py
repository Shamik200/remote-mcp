from fastmcp import FastMCP
import os
import aiosqlite
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")

mcp = FastMCP(name="Expense Tracker")

async def init_db():
    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute("""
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
async def add_expense(date: str, amount: float, category: str, subcategory: str, note: str = "") -> None:
    """Add a new expense to the database."""
    async with aiosqlite.connect(DB_PATH) as conn:
        await conn.execute("""
            INSERT INTO expenses (date, amount, category, subcategory, note)
            VALUES (?, ?, ?, ?, ?)
        """, (date, amount, category, subcategory, note))

@mcp.tool()
async def list_expenses() -> list[dict]:
    """List all expenses in the database."""
    async with aiosqlite.connect(DB_PATH) as conn:
        async with conn.execute("SELECT date, amount, category, subcategory, note FROM expenses") as cursor:
            rows = await cursor.fetchall()
            return [dict(zip(["date", "amount", "category", "subcategory", "note"], row)) for row in rows]

if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)

# fastmcp cloud
# convert fastapi app into fastmcp app