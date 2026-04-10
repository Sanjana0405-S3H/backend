from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route('/api/account', methods=['GET'])
def get_account():
    return jsonify({
        "address": "ALGO-7X8C-H5ZP-4Q3J-QVAI-6FRB-YP35-L2JE-YQBN-AFRK-JT6U",
        "total_balance": 1253.87,
        "available_balance": 1150.42,
        "cold_storage": 103.45,
        "status": "offline"
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)