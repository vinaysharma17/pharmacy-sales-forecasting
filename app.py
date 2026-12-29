from pathlib import Path

import pandas as pd
import streamlit as st

BASE = Path(__file__).parent
DRUGS = {
    'M01AB': 'Diclofenac group',
    'M01AE': 'Ibuprofen group',
    'N02BA': 'Aspirin group',
    'N02BE': 'Paracetamol group',
    'N05B': 'Anxiety medicines',
    'N05C': 'Sleep medicines',
    'R03': 'Asthma/COPD',
    'R06': 'Allergy',
}


@st.cache_data
def load():
    sales = pd.read_csv(BASE / 'data' / 'sales_clean.csv', parse_dates=['datum'])
    preds = pd.read_csv(BASE / 'results' / 'predictions.csv', parse_dates=['datum'])
    mae = pd.read_csv(BASE / 'results' / 'model_mae.csv', index_col=0)
    return sales, preds, mae


st.set_page_config(page_title='Pharmacy Sales Forecasting', layout='wide')
st.title('Pharmacy Sales Forecasting')

sales, preds, mae = load()
drug = st.selectbox('Drug group', list(DRUGS), format_func=lambda c: f'{c} ({DRUGS[c]})')

st.subheader('Actual vs XGBoost next-day forecast (test period)')
chart = preds.set_index('datum')[[f'{drug}_actual', f'{drug}_xgb']]
chart.columns = ['Actual', 'Forecast']
st.line_chart(chart)

st.subheader('Average error (MAE, lower is better)')
row = mae.loc[drug]
names = ['Yesterday', 'Last week', '7-day average', 'Random Forest', 'XGBoost']
keys = ['yesterday_MAE', 'last_week_MAE', 'avg7_MAE', 'rf_MAE', 'xgb_MAE']
for col, name, key in zip(st.columns(5), names, keys):
    col.metric(name, f'{row[key]:.2f}')

st.subheader('Monthly trend (average daily sales)')
series = sales.set_index('datum')[drug]
st.line_chart(series.resample('MS').mean())

left, right = st.columns(2)
with left:
    st.subheader('By month')
    by_month = series.groupby(series.index.month).mean()
    by_month.index = [f'{m:02d}' for m in by_month.index]
    st.bar_chart(by_month)
with right:
    st.subheader('By weekday (1 = Monday)')
    by_day = series.groupby(series.index.dayofweek).mean()
    by_day.index = [str(d + 1) for d in by_day.index]
    st.bar_chart(by_day)

st.caption('Data: Kaggle "Pharma sales data". The model was chosen using test-period error, '
           'so the reported error may be slightly optimistic.')
