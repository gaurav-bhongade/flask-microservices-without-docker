from flask import Flask, request
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv('MONGO_URI')

from pymongo.mongo_client import MongoClient

uri = MONGO_URI

# Create a new client and connect to the server
client = MongoClient(uri)

db = client.test 

collection = db['registration-db']


app = Flask(__name__)


@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.json)
    collection.insert_one(form_data)
    return 'data submitted successfully'

from flask import jsonify

@app.route('/get_data', methods=['GET'])
def get_data():
    data = collection.find()
    data = list(data)  # Convert cursor to list for easier handling

    for item in data:
        item.pop('_id', None)  # Safely remove '_id' key if present

    return jsonify({"data": data})



if __name__ == '__main__':
    app.run(host='localhost', port=9000, debug=True)