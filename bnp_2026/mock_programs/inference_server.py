"""Minimal HTTP server that loads a saved sklearn model and serves predictions.
POST JSON like: {"instances": [[...], [...]]}
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
import joblib
import numpy as np


MODEL_PATH = 'model.pkl'


class Handler(BaseHTTPRequestHandler):
    model = None

    def _set_json(self, code=200):
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()

    def do_POST(self):
        if Handler.model is None:
            self._set_json(500)
            self.wfile.write(json.dumps({'error': 'model not loaded'}).encode())
            return
        length = int(self.headers.get('Content-Length', 0))
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw)
            instances = np.array(payload.get('instances', []))
            preds = Handler.model.predict_proba(instances)[:, 1].tolist()
            self._set_json(200)
            self.wfile.write(json.dumps({'preds': preds}).encode())
        except Exception as e:
            self._set_json(400)
            self.wfile.write(json.dumps({'error': str(e)}).encode())


def run(host='0.0.0.0', port=8000):
    try:
        Handler.model = joblib.load(MODEL_PATH)
        print('Loaded model from', MODEL_PATH)
    except Exception as e:
        print('Could not load model:', e)
        Handler.model = None

    server = HTTPServer((host, port), Handler)
    print(f'Serving on http://{host}:{port}')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()


if __name__ == '__main__':
    run()
