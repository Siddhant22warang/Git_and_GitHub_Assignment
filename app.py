from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient
import json
import os

app = Flask(__name__)

client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017/"))
db = client["todo_database"]
collection = db["todo_items"]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api', methods=['GET'])
def api():
    with open('data.json', 'r') as f:
        data = json.load(f)
    return jsonify(data)

@app.route('/todo')
def todo():
    return render_template('todo.html')

@app.route('/submittodoitem', methods=['POST'])
def submittodoitem():
    data = request.get_json() if request.is_json else request.form
    item_name = data.get('itemName')
    item_description = data.get('itemDescription')

    if not item_name or not item_description:
        return jsonify({"error": "itemName and itemDescription are required"}), 400

    result = collection.insert_one({
        "itemName": item_name,
        "itemDescription": item_description
    })

    return jsonify({
        "status": "success",
        "inserted_id": str(result.inserted_id)
    }), 201

if __name__ == '__main__':
    app.run(debug=True)