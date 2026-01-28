import pandas as pd
from sqlalchemy import create_engine

# Create SQLAlchemy engine
engine = create_engine(
    "postgresql+psycopg2://postgres:postgres@localhost:5433/customer_churn_db"
)

print("Connected to PostgreSQL using SQLAlchemy!")

query = """
SELECT
    churn,
    COUNT(*) AS total_customers
FROM customer_churn
GROUP BY churn;
"""

df = pd.read_sql(query, engine)
print(df)

engine.dispose()
