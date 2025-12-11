import sqlite3

conn = sqlite3.connect("swapt.db")
c = conn.cursor()

users = [
    ("Sathursan", "sathursan@example.com", "employee"),
    ("Manager", "manager@example.com", "manager")
]

for name, email, role in users:
    c.execute(
        "INSERT OR IGNORE INTO users (name, email, role) VALUES (?, ?, ?)",
        (name, email, role)
    )

conn.commit()
conn.close()
print("Users inserted.")