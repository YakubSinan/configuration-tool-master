import os
import json
import argparse
from flask import Flask, jsonify, abort

app = Flask(__name__)


VALUES_DIR = "/data/values"

@app.route('/<app_name>', methods=['GET'])
def get_values(app_name):
   
    filename = f"{app_name}.value.json"
    file_path = os.path.join(VALUES_DIR, filename)

    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        abort(404, description="Values not found")

    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        return jsonify(data)
    except Exception as e:
        print(f"Error reading file: {e}")
        abort(500, description="Internal Server Error")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--values-dir', default='/data/values', help='Path to values dir')
  
    parser.add_argument('--listen', default='0.0.0.0:5002', help='Host:Port')
    args = parser.parse_args()

    VALUES_DIR = args.values_dir
    
    host, port = args.listen.split(':')
    print(f"Starting Values-Server on {host}:{port} using folder {VALUES_DIR}")
    
    app.run(host=host, port=int(port))