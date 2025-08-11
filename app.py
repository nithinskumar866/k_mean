
from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load('model/kmeans_model.pkl')
scaler = joblib.load('model/scaler.pkl')
model_features = joblib.load('model/model_features.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    form_data = {feature: float(request.form[feature]) for feature in model_features}
    df = pd.DataFrame([form_data])
    df_scaled = scaler.transform(df)
    cluster = model.predict(df_scaled)[0]
    return render_template('index.html', prediction_text=f'The customer belongs to cluster {cluster}')

if __name__ == '__main__':
    app.run(debug=True)
