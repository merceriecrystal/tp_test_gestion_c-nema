import sqlite3

def init_db(path='halls.db'):
	conn = sqlite3.connect(path)
	cur = conn.cursor()
	cur.execute('''
	CREATE TABLE IF NOT EXISTS halls (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		name TEXT NOT NULL,
		capacity INTEGER
	)
	''')
	conn.commit()
	conn.close()

if __name__ == '__main__':
	init_db('halls.db')

