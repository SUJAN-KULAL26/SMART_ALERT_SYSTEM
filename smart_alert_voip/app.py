from flask import Flask, render_template, jsonify
from alert_logic import check_sensor_and_call, get_recent_data

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/check')
def check():
    result = check_sensor_and_call()
    return jsonify({"status": result})

@app.route('/data')
def data():
    readings = get_recent_data()
    return jsonify(readings)

if __name__ == '__main__':
    app.run(debug=True)
