import pandas as pd

df = pd.read_csv("data/customer_churn.csv.csv")

# Basic Information
print(df.head())

print("\nShape of data:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nData info:")
print(df.info())

# Churn distribution
print("\nChurn distribution:")
print(df['Churn'].value_counts())

print("\nChurn percentage:")
print(df['Churn'].value_counts(normalize=True) * 100)

# Churn by Gender
print("\nChurn by Gender:")
gender_churn = df.groupby('Gender')['Churn'].value_counts(normalize=True) * 100
print(gender_churn)

# Age groups
bins = [18, 30, 45, 60, 100]
labels = ['18-30', '31-45', '46-60', '60+']
df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels)

print("\nChurn by Age Group:")
age_churn = (
    df.groupby('Age_Group', observed=True)['Churn']
    .value_counts(normalize=True) * 100
)
print(age_churn)

# Churn by Subscription Length
print("\nChurn by Subscription Length:")
subscription_churn = df.groupby('Subscription_Length_Months')['Churn'].mean() * 100
print(subscription_churn.head(10))

# Monthly Bill groups
bill_bins = [0, 30, 60, 90, 120]
bill_labels = ['Low', 'Medium', 'High', 'Very High']
df['Bill_Group'] = pd.cut(df['Monthly_Bill'], bins=bill_bins, labels=bill_labels)

print("\nChurn by Monthly Bill Group:")
bill_churn = (
    df.groupby('Bill_Group', observed=True)['Churn']
    .mean() * 100
)
print(bill_churn)
