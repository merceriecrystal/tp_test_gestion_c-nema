from flask import Flask, request, jsonify, render_template
import sqlite3
from flask_cors import CORS
import os

DB = os.path.join(os.path.dirname(__file__), 'movies.db')

def get_db():
	conn = sqlite3.connect(DB)
	conn.row_factory = sqlite3.Row
	return conn

app = Flask(__name__, template_folder='templates', static_folder='templates')
CORS(app)

@app.route('/')
def index():
	# Render UI homepage for this microservice
	return render_template('index.html')


@app.route('/api')
def api_index():
	return jsonify({'service':'les filme','endpoints':['/movies','/movies/<id>']})


@app.route('/health')
def health():
	try:
		conn = get_db()
		conn.execute('SELECT 1')
		conn.close()
		return jsonify({'status':'ok'}), 200
	except Exception as e:
		return jsonify({'status':'error','detail': str(e)}), 500


@app.route('/ui')
def ui():
	return render_template('index.html')

@app.route('/movies', methods=['GET'])
def list_movies():
	conn = get_db()
	cur = conn.execute('SELECT id, title, director, year FROM movies')
	movies = [dict(row) for row in cur.fetchall()]
	conn.close()
	return jsonify(movies)

@app.route('/movies/<int:movie_id>', methods=['GET'])
def get_movie(movie_id):
	conn = get_db()
	cur = conn.execute('SELECT id, title, director, year FROM movies WHERE id=?', (movie_id,))
	row = cur.fetchone()
	conn.close()
	if not row:
		return jsonify({'error':'not found'}), 404
	return jsonify(dict(row))

@app.route('/movies', methods=['POST'])
def create_movie():
	data = request.get_json() or {}
	title = data.get('title')
	director = data.get('director')
	year = data.get('year')
	if not title:
		return jsonify({'error':'title required'}), 400
	conn = get_db()
	cur = conn.execute('INSERT INTO movies(title,director,year) VALUES(?,?,?)', (title,director,year))
	conn.commit()
	movie_id = cur.lastrowid
	conn.close()
	return jsonify({'id': movie_id, 'title': title, 'director': director, 'year': year}), 201

if __name__ == '__main__':
	# create DB if missing
	if not os.path.exists(DB):
		from init_db import init_db
		init_db(DB)
	app.run(host='0.0.0.0', port=5000)

