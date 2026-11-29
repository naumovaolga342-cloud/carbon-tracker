import sqlite3


def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            photo_name TEXT,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()


def add_report(photo_name, category):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = 'INSERT INTO reports (photo_name, category) VALUES (?, ?)'
    cursor.execute(query, (photo_name, category))
    conn.commit()
    conn.close()
