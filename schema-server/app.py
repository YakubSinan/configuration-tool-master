import os
import json
import argparse
from flask import Flask, jsonify, abort

app = Flask(__name__)


SCHEMA_DIR = "/data/schemas"

@app.route('/<app_name>', methods=['GET'])
def get_schema(app_name):
    
    filename = f"{app_name}.schema.json"
    file_path = os.path.join(SCHEMA_DIR, filename)

    
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        abort(404, description="Schema not found")

    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        return jsonify(data)
    except Exception as e:
        print(f"Error reading file: {e}")
        abort(500, description="Internal Server Error")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--schema-dir', default='/data/schemas', help='Path to schema dir')
    parser.add_argument('--listen', default='0.0.0.0:5001', help='Host:Port')
    args = parser.parse_args()

    SCHEMA_DIR = args.schema_dir
    
    host, port = args.listen.split(':')
    print(f"Starting Server on {host}:{port} using folder {SCHEMA_DIR}")
    
    app.run(host=host, port=int(port))