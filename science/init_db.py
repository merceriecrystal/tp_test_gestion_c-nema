import sqlite3

def init_db(path='sessions.db'):
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        movie_id INTEGER NOT NULL,
        hall_id INTEGER NOT NULL,
        start_time TEXT NOT NULL,
        price REAL
    )
    ''')
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db('sessions.db')

import sqlite3

def init_db():
    conn = sqlite3.connect("database2.db")
    cursor = conn.cursor()

    # Création de la table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    # Insérer des données seulement si la table est vide
    cursor.execute("SELECT COUNT(*) FROM items")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.execute("INSERT INTO items (name) VALUES ('Apple')")
        cursor.execute("INSERT INTO items (name) VALUES ('Banana')")
        conn.commit()

    conn.close()
    print("Base de données initialisée !")

if __name__ == "__main__":
    init_db()
