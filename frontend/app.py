from flask import Flask, render_template, request
from datetime import datetime
import requests

BACKEND_URL = 'http://localhost:9000'

app = Flask(__name__)

@app.route('/')
def index():
    current_time = datetime.now().strftime("%H:%M:%S")
    day_of_week = datetime.now().strftime("%A")
    return render_template('index.html', current_time=current_time, day_of_week=day_of_week)

@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)

    requests.post(BACKEND_URL + '/submit', json=form_data)

    return 'data submitted successfully'

@app.route('/get_data', methods=['GET'])
def get_data():
    response = requests.get(BACKEND_URL + '/get_data')
    return response.json()

if __name__ == '__main__':
    app.run(host='localhost', port=8000,debug=True)
    