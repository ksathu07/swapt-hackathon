import sqlite3

conn = sqlite3.connect("swapt.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  email TEXT UNIQUE,
  role TEXT NOT NULL
);
""")

c.execute("""
CREATE TABLE IF NOT EXISTS attendance (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  date TEXT,
  punch_in TEXT,
  punch_out TEXT
);
""")

c.execute("""
CREATE TABLE IF NOT EXISTS tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER,
  date TEXT,
  task_desc TEXT,
  hours_spent REAL
);
""")

conn.commit()
conn.close()