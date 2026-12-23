"""StockVision entry point. Run with:  streamlit run app.py"""
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import streamlit as st

from src.config import APP_NAME, DEFAULT_HISTORY_YEARS, STOCKS
from src.data_loader import DataError, load_stock_data
from src.features import prepare_data
from src.ui.dashboard import analysis_tab, data_tab, overview_tab, predictions_tab
from src.ui.theme import load_css, page_header

# Must be the first Streamlit command
st.set_page_config(page_title=APP_NAME, page_icon="📈", layout="wide")

load_css()
page_header()

yesterday = datetime.now(ZoneInfo("America/New_York")).date() - timedelta(days=1)
default_start = yesterday - timedelta(days=365 * DEFAULT_HISTORY_YEARS)

# Sidebar dashboard: menu, stock and dates together
with st.sidebar:
    menu = {"Overview": "dashboard", "Analysis": "show_chart",
            "Predictions": "auto_awesome", "Data": "table_chart"}
    page = st.session_state.setdefault("page", "Overview")
    for name, icon in menu.items():
        st.button(name, key=f"menu_{name}", icon=f":material/{icon}:",
                  type="primary" if name == page else "secondary", width="stretch",
                  on_click=st.session_state.update, kwargs={"page": name})
    st.header("Choose data")
    company = st.selectbox("Company", list(STOCKS))
    start = st.date_input("Start date", default_start,
                          min_value=date(2000, 1, 1), max_value=yesterday)
    end = st.date_input("End date", yesterday,
                        min_value=date(2000, 1, 1), max_value=yesterday)
    if st.button("Refresh data"):
        st.cache_data.clear()
    st.caption("Data: Yahoo Finance. For education only, not financial advice.")

ticker = STOCKS[company]
currency = "₹" if ticker.endswith(".NS") else "$"

try:
    df = load_stock_data(ticker, start, end)
except DataError as error:
    st.error(str(error))
    st.stop()

model_data, latest_row = prepare_data(df)
st.subheader(f"{company} ({ticker})")

if page == "Overview":
    overview_tab(df, currency)
elif page == "Analysis":
    analysis_tab(df, model_data)
elif page == "Predictions":
    predictions_tab(model_data, latest_row, ticker, currency)
else:
    data_tab(df, ticker)