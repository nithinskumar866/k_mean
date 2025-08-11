
# Mall Customer Segmentation using K-Means

## 📌 Project Overview
This project implements a **K-Means Clustering** model to segment mall customers based on their **Age**, **Annual Income**, and **Spending Score**.  
The goal is to group customers into clusters for targeted marketing strategies.

## 📂 Folder Structure
```
kmeans_app/
│── app.py                  # Flask web application
│── model/
│   ├── kmeans_model.pkl    # Trained KMeans model
│   ├── scaler.pkl          # StandardScaler for preprocessing
│   ├── model_features.pkl  # Model feature names
│── templates/
│   ├── index.html          # Frontend form
│── dataset/
│   ├── mall_customers.csv  # Dataset
```

## 🚀 How to Run
1. Install dependencies:
```bash
pip install flask pandas scikit-learn joblib
```
2. Navigate to the project folder:
```bash
cd kmeans_app
```
3. Run the Flask app:
```bash
python app.py
```
4. Open in browser:
```
http://127.0.0.1:5000/
```

## 📊 Dataset
The dataset contains the following columns:
- **CustomerID**: Unique ID for each customer
- **Age**: Age of the customer
- **AnnualIncome**: Annual income in USD
- **SpendingScore**: Score assigned by the mall (1-100)

## 🖼 Future Work
- Add interactive visualizations of clusters
- Deploy the model using Docker or cloud platforms

![Mall Customers](mall_customers.png)
