from flask import Flask, jsonify
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

@app.route('/')
def home():
    return "SmartDeploy Running 🚀"

@app.route('/health')
def health():
    return jsonify(status="healthy"), 200

@app.route('/crash')
def crash():
    raise Exception("Simulated Crash!")

if __name__ == "__main__":
    app.run()