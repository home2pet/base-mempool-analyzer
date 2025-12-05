import sqlite3
import pandas as pd

conn = sqlite3.connect("mempool.db")

df = pd.read_sql_query("SELECT * FROM txs", conn)

if len(df) == 0:
    print("no data")
    exit()

df["value_eth"] = df["value"] / 1e18
df["gas_gwei"] = df["gas_price"] / 1e9

print("total txs:", len(df))
print("unique senders:", df["sender"].nunique())
print("median gas price:", df["gas_gwei"].median())
print("avg value:", df["value_eth"].mean())
print("top senders:")
print(df["sender"].value_counts().head(10))
