import pandas as pd
import joblib
import shap
import matplotlib.pyplot as plt

bundle = joblib.load("models/fraud_model.pkl")
sample = pd.read_csv("data/sample.csv")

explainer = shap.TreeExplainer(bundle["model"])
values = explainer.shap_values(sample)

shap.summary_plot(values, sample, show=False)
plt.tight_layout()
plt.savefig("images/shap_summary.png")
print("SHAP chart saved in images folder")
