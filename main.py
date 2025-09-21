from flask import Flask, jsonify, Response
import sqlite3
from database import get_db_connection
from urllib.parse import unquote
import json

app = Flask(__name__)

def json_response(data, status_code=200):
    response = Response(
        json.dumps(data, indent=2, ensure_ascii=False),
        status=status_code,
        mimetype='application/json; charset=utf-8'
    )
    response.headers['Content-Type'] = 'application/json; charset=utf-8'
    return response

@app.route('/', methods=['GET'])
def home():
    return json_response({
        'Welcome to the Indian Banks API!': {
            '1. Get all banks': {
                'url': '/banks',
                'method': 'GET',
                'example': 'http://127.0.0.1:5000/banks'
            },
            '2. Get branches by bank': {
                'url': '/branches/<bank_name>',
                'method': 'GET', 
                'example': 'http://127.0.0.1:5000/branches/STATE BANK OF INDIA'
            },
            '3. Get branch by IFSC': {
                'url': '/branch/<ifsc_code>',
                'method': 'GET',
                'example': 'http://127.0.0.1:5000/branch/SBIN0000001'
            }
        }
    })

@app.route('/banks', methods=['GET'])
def get_banks():
    
    conn = get_db_connection()
    
    db_cursor = conn.cursor()
    db_cursor.execute("SELECT DISTINCT bank_name FROM branches ORDER BY bank_name")
    rows = db_cursor.fetchall()

    if rows:
        banks = [row['bank_name'] for row in rows]
        conn.close()
        return json_response(banks)
    else:
        conn.close()
        return json_response({'error': 'No banks found in the database.'}, 404)

@app.route('/branches/<bank_name>', methods=['GET'])
def get_branches_by_bank(bank_name):
    
    if not bank_name:
        return json_response({'error': 'Bank name is required.'}, 400)

    decoded_bank_name = unquote(bank_name)
    
    conn = get_db_connection()
    db_cursor = conn.cursor()
    db_cursor.execute("SELECT * FROM branches WHERE bank_name LIKE ? ORDER BY branch", [f'%{decoded_bank_name.upper()}%'])
    branches = db_cursor.fetchall()

    if branches:
        branches_list = [dict(branch) for branch in branches]
        conn.close()
        return json_response(branches_list)
    else:
        conn.close()
        return json_response({'error': f"No branches found for bank '{decoded_bank_name}'."}, 404)

@app.route('/branch/<ifsc_code>', methods=['GET'])
def get_branch_details(ifsc_code):
    
    if not ifsc_code:
        return json_response({'error': 'IFSC code is required.'}, 400)

    conn = get_db_connection()
    db_cursor = conn.cursor()
    db_cursor.execute("SELECT * FROM branches WHERE ifsc = ?", [ifsc_code.upper()])
    branch = db_cursor.fetchone()

    if branch:
        conn.close()
        return json_response(dict(branch))
    else:
        conn.close()
        return json_response({'error': f"No branch found for IFSC code '{ifsc_code}'."}, 404)
   
if __name__ == '__main__':
    app.run(debug=True)