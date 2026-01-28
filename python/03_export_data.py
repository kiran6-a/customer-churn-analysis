# Export data for Power BI
import pandas as pd

# Load dataset
df = pd.read_csv("data/customer_churn.csv.csv")

# Export for Power BI
df.to_csv("data/customer_churn_for_powerbi.csv", index=False)

print("Data exported for Power BI successfully")