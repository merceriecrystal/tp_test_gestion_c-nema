from flask import Flask, request, jsonify, render_template
import sqlite3
from flask_cors import CORS
import os

DB = os.path.join(os.path.dirname(__file__), 'halls.db')

def get_db():
	conn = sqlite3.connect(DB)
	conn.row_factory = sqlite3.Row
	return conn

app = Flask(__name__, template_folder='templates', static_folder='templates')
CORS(app)

@app.route('/')
def index():
	return render_template('index.html')


@app.route('/api')
def api_index():
	return jsonify({'service':'sale','endpoints':['/halls','/halls/<id>']})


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

@app.route('/halls', methods=['GET'])
def list_halls():
	conn = get_db()
	cur = conn.execute('SELECT id, name, capacity FROM halls')
	rows = [dict(r) for r in cur.fetchall()]
	conn.close()
	return jsonify(rows)

@app.route('/halls', methods=['POST'])
def create_hall():
	data = request.get_json() or {}
	name = data.get('name')
	capacity = data.get('capacity')
	if not name:
		return jsonify({'error':'name required'}), 400
	conn = get_db()
	cur = conn.execute('INSERT INTO halls(name,capacity) VALUES(?,?)', (name,capacity))
	conn.commit()
	hall_id = cur.lastrowid
	conn.close()
	return jsonify({'id': hall_id, 'name': name, 'capacity': capacity}), 201

if __name__ == '__main__':
	if not os.path.exists(DB):
		from init_db import init_db
		init_db(DB)
	app.run(host='0.0.0.0', port=5001)

