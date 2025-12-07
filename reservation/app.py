from flask import Flask, request, jsonify, render_template
import sqlite3
from flask_cors import CORS
import os
import requests

DB = os.path.join(os.path.dirname(__file__), 'reservation.db')

def get_db():
	conn = sqlite3.connect(DB)
	conn.row_factory = sqlite3.Row
	return conn

app = Flask(__name__, template_folder='templates', static_folder='templates')
CORS(app)

@app.route('/')
def index():
	# Fetch list of films from les_filme microservice to show in the UI
	LES_FILME_URL = os.environ.get('LES_FILME_URL', 'http://localhost:5000')
	movies = []
	try:
		r = requests.get(f"{LES_FILME_URL}/movies", timeout=2)
		if r.status_code == 200:
			movies = r.json()
	except Exception:
		movies = []
	return render_template('index.html', movies=movies)


@app.route('/api')
def api_index():
	return jsonify({'service':'reservation','endpoints':['/reservations','/reserve']})


@app.route('/health')
def health():
	try:
		conn = get_db()
		conn.execute('SELECT 1')
		conn.close()
		return jsonify({'status':'ok'}), 200
	except Exception as e:
		return jsonify({'status':'error','detail': str(e)}), 500

@app.route('/reservations', methods=['GET'])
def list_res():
	conn = get_db()
	cur = conn.execute('SELECT id, session_id, seat, customer FROM reservations')
	rows = [dict(r) for r in cur.fetchall()]
	conn.close()
	return jsonify(rows)

@app.route('/reserve', methods=['POST'])
def create_res():
	data = request.get_json() or {}
	session_id = data.get('session_id')
	seat = data.get('seat')
	customer = data.get('customer')
	if not session_id or not seat:
		return jsonify({'error':'session_id and seat required'}), 400
	# verify that the selected session/film exists in les_filme microservice
	LES_FILME_URL = os.environ.get('LES_FILME_URL', 'http://localhost:5000')
	try:
		check = requests.get(f"{LES_FILME_URL}/movies/{int(session_id)}", timeout=2)
		if check.status_code == 404:
			return jsonify({'error':'selected film/session not found'}), 400
	except Exception as e:
		return jsonify({'error':'could not verify film existence','detail': str(e)}), 500
	conn = get_db()
	cur = conn.execute('INSERT INTO reservations(session_id,seat,customer) VALUES(?,?,?)', (session_id,seat,customer))
	conn.commit()
	res_id = cur.lastrowid
	conn.close()
	return jsonify({'id': res_id}), 201

if __name__ == '__main__':
	if not os.path.exists(DB):
		from init_db import init_db
		init_db(DB)
	app.run(host='0.0.0.0', port=5003)


@app.route('/ui')
def ui():
    return render_template('index.html')

