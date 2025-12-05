import json
from flask import render_template, request, jsonify
from app import app

def load_data():
    with open('data/metadata.json') as f:
        return json.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/browse')
def browse():
    data = load_data()
    return render_template('browse.html', data=data)

@app.route('/search')
def search():
    query = request.args.get('q', '')
    data = load_data()
    results = [item for item in data if query.lower() in item['title'].lower() or query.lower() in item['description'].lower()]
    return render_template('search_results.html', results=results, query=query)

@app.route('/api/data')
def api_data():
    return jsonify(load_data())
