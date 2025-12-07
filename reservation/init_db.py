import sqlite3

def init_db(path='reservation.db'):
	conn = sqlite3.connect(path)
	cur = conn.cursor()
	cur.execute('''
	CREATE TABLE IF NOT EXISTS reservations (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		session_id INTEGER NOT NULL,
		seat TEXT NOT NULL,
		customer TEXT
	)
	''')
	conn.commit()
	conn.close()

if __name__ == '__main__':
	init_db('reservation.db')

