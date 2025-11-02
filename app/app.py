"""
Flask application for ML model serving.
"""

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    # Get data from request
    data = request.json
    
    # Make prediction
    # prediction = model.predict(data)
    
    return jsonify({'prediction': None})

if __name__ == '__main__':
    app.run(debug=True)