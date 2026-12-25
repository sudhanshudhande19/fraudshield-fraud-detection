# FraudShield: Explainable Credit Card Fraud Detection

Detects suspicious card transactions using MySQL, Python, XGBoost, SHAP, FastAPI and Streamlit.
## Problem
Card fraud is rare but costly. This project flags suspicious
transactions and explains which features drive the model.

## Features
- SQL analysis of fraud patterns
- Behaviour features (last 24 hours activity, amount vs past average, distance)
- Time-based train/validation/test split
- Cost-based decision threshold
- SHAP explainability, FastAPI API and Streamlit app

## Tech Stack
MySQL, Python, Pandas, Matplotlib, Seaborn, Scikit-learn,
XGBoost, SHAP, FastAPI, Streamlit, Power BI

## Project Structure
```
sql/      database, table and analysis queries
python/   data loading, EDA, training, SHAP, API, app
images/   charts and screenshots
data/     dataset (not uploaded)
models/   saved model (not uploaded)
```

## Dataset
Simulated (synthetic) data: search Kaggle for "kartik2112 fraud-detection".
Download `fraudTrain.csv` into the `data` folder.

## Run (from the project folder)
1. `pip install -r requirements.txt`
2. In MySQL Workbench run `sql/01_create_database.sql` and `sql/02_create_table.sql`
3. Set your password in `python/config.py` (do not push your real password to GitHub)
4. `python python/01_load_data.py`
5. Run `sql/03_analysis.sql` in MySQL Workbench
6. `python python/02_eda.py`
7. `python python/03_train_model.py`
8. `python python/04_explain.py`
9. `uvicorn api:app --app-dir python` (keep it running, docs at http://127.0.0.1:8000/docs)
10. In a second terminal: `streamlit run python/app.py`

## Power BI
Get Data > MySQL database > server `localhost`, database `fraudshield`.
Add cards (total transactions, frauds), a bar chart (fraud by category),
a line chart (fraud by hour) and a map (fraud amount by state).

## Results
| Metric (XGBoost, test data) | Score |
|---|---|
| PR-AUC | X |
| Precision | Y |
| Recall | Z |

## Key Findings
- Highest fraud rate category: ...
- Most frauds happen during: ...
- Average fraud amount vs normal amount: ...

## Screenshots
![Dashboard](images/dashboard.png)
![App](images/app.png)
![API](images/api.png)
![Fraud by category](images/fraud_by_category.png)
![SHAP summary](images/shap_summary.png)

## Limitations
The data is synthetic. The API expects `txns_24h` and `amt_vs_avg` as inputs;
a production system would calculate them from transaction history.

## Future Improvements
- Calculate behaviour features automatically from transaction history
- Deploy the app online with Docker

## Author
Sudhanshu Dhande, B.Tech CSE (AI & ML)