import sqlite3

conn = sqlite3.connect("finansmart.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS gastos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    categoria TEXT,
    monto REAL
)
""")

conn.commit()
conn.close()

print("Base de datos creada")