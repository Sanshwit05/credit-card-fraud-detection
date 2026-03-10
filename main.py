from src.data_loader import load_data
from src.preprocess import preprocess_data
from src.train_model import train_model
from src.evaluate_model import evaluate

import matplotlib.pyplot as plt
import seaborn as sns

def plot_fraud_distribution(data):

    sns.countplot(x="Class", data=data)
    plt.title("Fraud vs Normal Transactions")
    plt.savefig("outputs/fraud_distribution.png")
    plt.show()

def main():
    data = load_data("data/creditcard.csv")

    plot_fraud_distribution(data)

    X_train, X_test, y_train, y_test = preprocess_data(data)

    model = train_model(X_train, y_train)

    evaluate(model, X_test, y_test)

if __name__ == "__main__":
    main()