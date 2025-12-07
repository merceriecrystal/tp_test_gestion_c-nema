from flask import Flask, render_template, request, Response, jsonify
import requests
from flask_cors import CORS
import os

app = Flask(__name__, template_folder='templates')
CORS(app)

# Map simple service names to internal Docker compose service addresses
SERVICE_MAP = {
    'movies': 'http://les_filme:5000',
    'sale': 'http://sale_service:5001',
    'science': 'http://science_service:5002',
    'reservation': 'http://reservation_service:5003'
}


@app.route('/')
def home():
    services = [
        {'name': 'Les Filme', 'url': 'http://localhost:5000', 'internal': SERVICE_MAP['movies']},
        {'name': 'Sale (Halls)', 'url': 'http://localhost:5001', 'internal': SERVICE_MAP['sale']},
        {'name': 'Reservation', 'url': 'http://localhost:5003', 'internal': SERVICE_MAP['reservation']}
    ]
    return render_template('home.html', services=services)


@app.route('/api/<service>/<path:path>', methods=['GET','POST','PUT','DELETE','PATCH'])
def proxy(service, path):
    # simple proxy to internal services by service key
    target_base = SERVICE_MAP.get(service)
    if not target_base:
        return jsonify({'error': 'unknown service'}), 404

    target_url = f"{target_base}/{path}"
    try:
        if request.method == 'GET':
            resp = requests.get(target_url, params=request.args, timeout=10)
        else:
            resp = requests.request(request.method, target_url, json=request.get_json(silent=True), headers={k:v for k,v in request.headers.items() if k.lower()!='host'}, timeout=10)
    except requests.RequestException as e:
        return jsonify({'error': 'upstream error', 'details': str(e)}), 502

    excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
    headers = [(name, value) for (name, value) in resp.raw.headers.items() if name.lower() not in excluded_headers] if getattr(resp, 'raw', None) else [(k,v) for k,v in resp.headers.items() if k.lower() not in excluded_headers]
    return Response(resp.content, resp.status_code, headers)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
