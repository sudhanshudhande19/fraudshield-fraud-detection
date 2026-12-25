import numpy as np
import pandas as pd
import joblib
from sqlalchemy import create_engine
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import average_precision_score, precision_score, recall_score
from xgboost import XGBClassifier
from config import DB_URL
from features import make_features, FEATURES

engine = create_engine(DB_URL)
df = pd.read_sql("SELECT * FROM transactions", engine, parse_dates=["trans_time"])
df["amt"] = df["amt"].astype(float)
df = make_features(df)

categories = sorted(df["category"].unique())
df["category_code"] = df["category"].map({c: i for i, c in enumerate(categories)})

# Split by time: old data to train, newer data to validate and test
df = df.sort_values("trans_time")
n = len(df)
train = df.iloc[:int(n * 0.6)]
valid = df.iloc[int(n * 0.6):int(n * 0.8)]
test = df.iloc[int(n * 0.8):]

models = {
    "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "Random Forest": RandomForestClassifier(n_estimators=100, max_depth=12, n_jobs=-1, random_state=42),
    "XGBoost": XGBClassifier(n_estimators=200, max_depth=5, learning_rate=0.1, random_state=42),
}

print("Validation PR-AUC")
for name, model in models.items():
    model.fit(train[FEATURES], train["is_fraud"])
    prob = model.predict_proba(valid[FEATURES])[:, 1]
    print(name, round(average_precision_score(valid["is_fraud"], prob), 3))

# XGBoost is the final model. Check the comparison above.
model = models["XGBoost"]

# Choose the threshold with the lowest cost
# Missed fraud = we lose the amount. False alarm = 5 (assumed checking cost)
prob = model.predict_proba(valid[FEATURES])[:, 1]
best_threshold, best_cost = 0.5, float("inf")
for t in np.arange(0.01, 1.0, 0.01):
    flag = prob >= t
    missed = valid.loc[~flag & (valid["is_fraud"] == 1), "amt"].sum()
    false_alarms = (flag & (valid["is_fraud"] == 0)).sum()
    cost = missed + 5 * false_alarms
    if cost < best_cost:
        best_threshold, best_cost = float(t), cost

prob = model.predict_proba(test[FEATURES])[:, 1]
pred = prob >= best_threshold
print("\nTest results (XGBoost)")
print("PR-AUC   :", round(average_precision_score(test["is_fraud"], prob), 3))
print("Precision:", round(precision_score(test["is_fraud"], pred), 3))
print("Recall   :", round(recall_score(test["is_fraud"], pred), 3))
print("Threshold:", round(best_threshold, 2))

joblib.dump({"model": model, "threshold": best_threshold,
             "categories": categories}, "models/fraud_model.pkl")
test[FEATURES].head(2000).to_csv("data/sample.csv", index=False)
print("Model saved")
