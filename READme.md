# Credit Card Fraud Detection System

## Overview

This project uses machine learning to detect fraudulent credit card transactions. Fraud detection is a critical problem in financial systems where fraudulent activities must be detected quickly and accurately.

This project demonstrates how machine learning models can be trained on historical transaction data to identify suspicious patterns.

## Features

* Data analysis using Pandas and NumPy
* Fraud pattern visualization
* Machine learning classification using Random Forest
* Model evaluation using precision, recall, and F1 score
* Fraud distribution visualization

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Seaborn

## Dataset

Download the dataset from Kaggle:

https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

Place the downloaded file inside the project directory:

data/creditcard.csv

## Project Structure

credit-card-fraud-detection
│
├── data
├── notebooks
├── src
├── outputs
├── main.py
├── requirements.txt
└── README.md

## Installation

Clone the repository

git clone https://github.com/yourusername/credit-card-fraud-detection.git

Create virtual environment

py -3.10 -m venv venv

Activate environment

venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

## Run the Project

python main.py

## Model Evaluation

The model is evaluated using:

* Precision
* Recall
* F1 Score

These metrics are especially important for imbalanced datasets like fraud detection.

## Future Improvements

* Use XGBoost
* Apply SMOTE for class imbalance
* Build a real-time fraud detection API
* Deploy using Streamlit

## Author

Sanshwit Kumar
