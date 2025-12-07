from flask import Flask, request, jsonify, render_template
import sqlite3
from flask_cors import CORS
import os
import logging

DB = os.path.join(os.path.dirname(__file__), 'sessions.db')

def get_db():
	conn = sqlite3.connect(DB)
	conn.row_factory = sqlite3.Row
	return conn

app = Flask(__name__, template_folder='templates', static_folder='templates')
CORS(app)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('science')

@app.route('/health')
def health():
	# basic health check
	try:
		conn = get_db()
		conn.execute('SELECT 1')
		conn.close()
		return jsonify({'status':'ok'}), 200
	except Exception as e:
		logger.exception('Health check DB error')
		return jsonify({'status':'error','detail': str(e)}), 500

@app.route('/')
def index():
	return render_template('index.html')


@app.route('/api')
def api_index():
	return jsonify({'service':'science','endpoints':['/sessions','/sessions/<id>']})


@app.route('/ui')
def ui():
	return render_template('index.html')

@app.route('/sessions', methods=['GET'])
def list_sessions():
	try:
		conn = get_db()
		cur = conn.execute('SELECT id, movie_id, hall_id, start_time, price FROM sessions')
		rows = [dict(r) for r in cur.fetchall()]
		conn.close()
		return jsonify(rows)
	except Exception as e:
		logger.exception('Failed to list sessions')
		return jsonify({'error':'failed to list sessions','detail':str(e)}), 500


@app.route('/sessions/<int:sid>', methods=['GET'])
def get_session(sid):
	try:
		conn = get_db()
		cur = conn.execute('SELECT id, movie_id, hall_id, start_time, price FROM sessions WHERE id=?', (sid,))
		row = cur.fetchone()
		conn.close()
		if not row:
			return jsonify({'error':'not found'}), 404
		return jsonify(dict(row))
	except Exception as e:
		logger.exception('Failed to get session')
		return jsonify({'error':'failed','detail':str(e)}), 500

@app.route('/sessions', methods=['POST'])
def create_session():
	data = request.get_json() or {}
	movie_id = data.get('movie_id')
	hall_id = data.get('hall_id')
	start_time = data.get('start_time')
	price = data.get('price')
	if movie_id is None or hall_id is None or not start_time:
		return jsonify({'error':'movie_id, hall_id and start_time required'}), 400

	try:
		movie_id = int(movie_id)
		hall_id = int(hall_id)
	except Exception:
		return jsonify({'error':'movie_id and hall_id must be integers'}), 400

	try:
		conn = get_db()
		cur = conn.execute('INSERT INTO sessions(movie_id,hall_id,start_time,price) VALUES(?,?,?,?)', (movie_id,hall_id,start_time,price))
		conn.commit()
		sid = cur.lastrowid
		conn.close()
		logger.info('Created session %s', sid)
		return jsonify({'id': sid}), 201
	except Exception as e:
		logger.exception('Failed to create session')
		return jsonify({'error':'failed to create session','detail':str(e)}), 500

if __name__ == '__main__':
	if not os.path.exists(DB):
		from init_db import init_db
		init_db(DB)
	app.run(host='0.0.0.0', port=5002)

