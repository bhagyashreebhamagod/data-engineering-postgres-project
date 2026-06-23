import pandas as pd
from sqlalchemy import create_engine

# Read CSV
df = pd.read_csv("data/sales.csv")

# PostgreSQL connection
engine = create_engine(
    "postgresql+psycopg2://postgres:postgres123@localhost:5432/salesdb"
)

# Load data
df.to_sql(
    "sales",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data loaded successfully!")
