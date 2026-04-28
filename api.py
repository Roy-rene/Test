
from flask import Flask, jsonify, send_from_directory
import json
import random
import os

app = Flask(__name__, static_folder='.')

def load_signes():
    try:
        with open('signes.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return None

signes = load_signes()

@app.route('/fa/random', methods=['GET'])
def random_signe():
    if signes is None:
        return jsonify({'error': 'Fichier signes.json introuvable'}), 500
    
    signe = random.choice(signes)
    return jsonify({
        'signe': signe['nom'],
        'description': signe['description']
    })

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    app.run(debug=True, port=3000)