# Customer Churn Prediction using Logistic Regression

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Dataset

df = pd.read_csv("data/customer_churn.csv.csv")

# Select x (Features) and y (Target)


X = df[['Age', 'Subscription_Length_Months', 'Monthly_Bill', 'Total_Usage_GB']]


y = df['Churn']

print("\nSelected Features:")
print(X.columns)

# Train-test split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTrain-test split done")
print("Training rows:", X_train.shape[0])
print("Testing rows:", X_test.shape[0])

#Logistic Regression model
model = LogisticRegression(max_iter=1000)

# Train the model
model.fit(X_train, y_train)

print("\nModel training completed")

# Predict churn on test data
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("\nModel Accuracy:", accuracy)

# Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
