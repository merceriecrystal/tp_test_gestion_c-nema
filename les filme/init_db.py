import sqlite3

def init_db(path='movies.db'):
	conn = sqlite3.connect(path)
	cur = conn.cursor()
	cur.execute('''
	CREATE TABLE IF NOT EXISTS movies (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		title TEXT NOT NULL,
		director TEXT,
		year INTEGER
	)
	''')
	conn.commit()
	conn.close()

if __name__ == '__main__':
	init_db('movies.db')

