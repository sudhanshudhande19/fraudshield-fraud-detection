import pandas as pd
from sqlalchemy import create_engine
from config import DB_URL

df = pd.read_csv("data/fraudTrain.csv")

df = df.rename(columns={"trans_date_trans_time": "trans_time",
                        "long": "lon", "merch_long": "merch_lon"})

columns = ["trans_time", "cc_num", "merchant", "category", "amt", "state",
           "lat", "lon", "dob", "merch_lat", "merch_lon", "is_fraud"]
df = df[columns]

engine = create_engine(DB_URL)
df.to_sql("transactions", engine, if_exists="append", index=False, chunksize=10000)

print("Rows loaded:", len(df))
