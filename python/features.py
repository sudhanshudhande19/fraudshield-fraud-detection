import numpy as np
import pandas as pd

FEATURES = ["amt", "hour", "day", "age", "distance_km",
            "category_code", "txns_24h", "amt_vs_avg"]


def make_features(df):
    df = df.sort_values(["cc_num", "trans_time"]).reset_index(drop=True)

    df["hour"] = df["trans_time"].dt.hour
    df["day"] = df["trans_time"].dt.dayofweek
    df["age"] = (df["trans_time"] - pd.to_datetime(df["dob"])).dt.days // 365

    # Approximate distance between home and merchant
    lat_km = (df["lat"] - df["merch_lat"]) * 111
    lon_km = (df["lon"] - df["merch_lon"]) * 111 * np.cos(np.radians(df["lat"]))
    df["distance_km"] = np.sqrt(lat_km ** 2 + lon_km ** 2)

    # Transactions by the same card in the last 24 hours (including this one)
    rolled = df.groupby("cc_num").rolling("24h", on="trans_time")["amt"].count()
    df["txns_24h"] = rolled.values

    # Current amount compared with the card's PAST average only
    past_total = df.groupby("cc_num")["amt"].cumsum() - df["amt"]
    past_count = df.groupby("cc_num").cumcount()
    df["amt_vs_avg"] = (df["amt"] / (past_total / past_count)).fillna(1)

    return df
