import pandas as pd
import sqlite3

# Load dataset
df = pd.read_excel("data/online_retail.xlsx")

# Clean data
df = df.dropna(subset=["CustomerID"])
df = df[df["Quantity"] > 0]

# Save cleaned dataset
df.to_csv("data/processed_data.csv", index=False)

# Load into SQLite
conn = sqlite3.connect("ecommerce.db")
df.to_sql("online_retail", conn, if_exists="replace", index=False)

print("Data loaded into SQLite database successfully!")
