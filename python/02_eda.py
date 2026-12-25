import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
from config import DB_URL

engine = create_engine(DB_URL)
df = pd.read_sql("SELECT * FROM transactions", engine, parse_dates=["trans_time"])
df["hour"] = df["trans_time"].dt.hour

# Fraud rate by category
rate = df.groupby("category")["is_fraud"].mean().sort_values()
rate.plot(kind="barh", figsize=(8, 6), title="Fraud Rate by Category")
plt.tight_layout()
plt.savefig("images/fraud_by_category.png")
plt.close()

# Fraud count by hour
sns.countplot(data=df[df["is_fraud"] == 1], x="hour")
plt.title("Fraud Count by Hour")
plt.savefig("images/fraud_by_hour.png")
plt.close()

# Amount: normal vs fraud
sns.boxplot(data=df, x="is_fraud", y="amt", showfliers=False)
plt.title("Amount: Normal (0) vs Fraud (1)")
plt.savefig("images/amount.png")
plt.close()

print("Charts saved in images folder")
