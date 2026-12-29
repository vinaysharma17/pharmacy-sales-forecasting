# Pharmacy Sales Forecasting

Next-day sales forecasting for 8 drug groups (ATC codes) from a pharmacy.

**Live dashboard:** https://pharmacy-sales-forecasting-xp5japqt6nsxtufmj5bayb.streamlit.app/

![Dashboard](charts/dashboard.png)

## Data
Kaggle "Pharma sales data" (`salesdaily.csv`), 2014 to 2019.
The partial first and last days were removed (2,104 days kept). All-zero days were kept.

## Method
- Time-based split: the last 365 days (8 Oct 2018 to 7 Oct 2019) are the test set.
- Baselines: yesterday, same day last week, previous 7-day average.
- Models: Random Forest and XGBoost, one per drug group.
- Features: sales 1 and 7 days earlier, previous 7 and 28 day averages, weekday, month.
- Only past sales are used as inputs, to avoid data leakage.

## Results (MAE, lower is better)

| Group | Yesterday | Last week | 7-day avg | Random Forest | XGBoost |
|---|---|---|---|---|---|
| M01AB | 3.27 | 3.14 | 2.36 | 2.31 | 2.26 |
| M01AE | 2.22 | 2.20 | 1.67 | 1.72 | 1.70 |
| N02BA | 2.17 | 2.12 | 1.63 | 1.65 | 1.61 |
| N02BE | 12.22 | 12.05 | 9.66 | 9.46 | 9.14 |
| N05B | 4.36 | 4.53 | 3.55 | 3.28 | 3.21 |
| N05C | 1.14 | 1.09 | 0.94 | 0.86 | 0.85 |
| R03 | 7.91 | 8.20 | 6.10 | 5.85 | 5.83 |
| R06 | 2.24 | 2.34 | 1.70 | 1.67 | 1.66 |

XGBoost beat the 7-day average for 7 of 8 groups (not M01AE), by roughly 1% to 10%.

## Seasonality
- **N02BE (paracetamol group):** higher in colder months, with a sharp rise in September and October, possibly due to fever and colds during the change of season.
- **R06 (antihistamines):** peaks in April to June, possibly due to pollen and dust allergy.
- **R03 (asthma/COPD):** lowest in July and August, possibly due to fewer respiratory infections.

These explanations are likely reasons, not tested by this analysis.

![Seasonality by month](charts/month_seasonality.png)

## Limitations
- Forecasts stay close to the average level and miss sudden spikes.
- The model was chosen using test-set error, so results may be slightly optimistic.
- The dashboard shows saved predictions; it does not retrain the model.

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```

## Tools
Python, Pandas, scikit-learn, XGBoost, Streamlit, Google Colab
