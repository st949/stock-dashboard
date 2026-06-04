import streamlit as st
import pandas as pd
from data.fetcher import (
    get_stock_data, get_stock_info, get_current_price,
    add_moving_averages, add_rsi, add_bollinger_bands
)
from components.charts import candlestick_chart, rsi_chart, comparison_chart
from components.metrics import render_price_card, render_info_cards

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="StockPulse · Market Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Global CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Syne:wght@400;600;800&display=swap');

    html, body, [class*="css"] {
        background-color: #0d1117 !important;
        color: #c9d1d9;
        font-family: 'Syne', sans-serif;
    }
    .stApp { background-color: #0d1117; }
    section[data-testid="stSidebar"] {
        background-color: #010409 !important;
        border-right: 1px solid #21262d;
    }
    .stButton > button {
        background: linear-gradient(135deg, #00d4aa, #00b894);
        color: #0d1117;
        border: none;
        border-radius: 8px;
        font-weight: 700;
        font-family: 'Syne', sans-serif;
        letter-spacing: 0.5px;
        transition: all 0.2s;
    }
    .stButton > button:hover { opacity: 0.85; transform: translateY(-1px); }
    .stTextInput input, .stSelectbox select, div[data-baseweb="select"] {
        background-color: #161b22 !important;
        color: #c9d1d9 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        background-color: #161b22;
        border-radius: 10px;
        border: 1px solid #30363d;
        padding: 4px;
        gap: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 7px;
        color: #8b949e;
        font-family: 'Syne', sans-serif;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #00d4aa !important;
        color: #0d1117 !important;
    }
    hr { border-color: #21262d; }
    h1, h2, h3 { font-family: 'Syne', sans-serif; }
    .stSpinner > div { border-top-color: #00d4aa !important; }
</style>
""", unsafe_allow_html=True)


# ─── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 10px 0 20px 0;">
        <div style="font-size: 28px; font-weight: 800; color: #00d4aa; font-family: 'Syne', sans-serif; letter-spacing: -1px;">
            📈 StockPulse
        </div>
        <div style="font-size: 12px; color: #8b949e; letter-spacing: 2px;">MARKET DASHBOARD</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🔍 Search Stock")
    ticker_input = st.text_input("Ticker Symbol", value="AAPL", placeholder="e.g. AAPL, TSLA, MSFT")

    st.markdown("### ⏱ Time Period")
    period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y", "2y", "5y"], index=2)

    st.markdown("### 📊 Chart Options")
    show_ma = st.checkbox("Moving Averages (MA20, MA50, MA200)", value=True)
    show_bb = st.checkbox("Bollinger Bands", value=False)
    show_rsi = st.checkbox("RSI Indicator", value=True)

    st.markdown("### ⚖️ Compare Stocks")
    compare_input = st.text_input("Add tickers (comma separated)", placeholder="MSFT, GOOGL, AMZN")

    st.markdown("---")
    search_btn = st.button("🚀 Analyze", use_container_width=True)

    st.markdown("""
    <div style="margin-top: 20px; padding: 12px; background: #161b22; border-radius: 8px; border: 1px solid #30363d;">
        <div style="font-size: 11px; color: #8b949e; text-align: center;">
            Data powered by Yahoo Finance<br>
            <span style="color: #30363d;">·</span> Refreshed on demand
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─── Main Content ────────────────────────────────────────────────────────────
ticker = ticker_input.strip().upper()

if "last_ticker" not in st.session_state:
    st.session_state.last_ticker = ""
    st.session_state.stock_data = None
    st.session_state.stock_info = None
    st.session_state.price_data = None

if search_btn or (ticker and ticker != st.session_state.last_ticker):
    with st.spinner(f"Fetching data for {ticker}..."):
        try:
            st.session_state.stock_data = get_stock_data(ticker, period=period)
            st.session_state.stock_info = get_stock_info(ticker)
            st.session_state.price_data = get_current_price(ticker)
            st.session_state.last_ticker = ticker
        except Exception as e:
            st.error(f"❌ Error: {e}")
            st.stop()

if st.session_state.stock_data is None:
    st.markdown("""
    <div style="text-align: center; padding: 80px 20px;">
        <div style="font-size: 64px; margin-bottom: 20px;">📈</div>
        <div style="font-size: 28px; font-weight: 800; color: #e6edf3; font-family: 'Syne', sans-serif;">
            Welcome to StockPulse
        </div>
        <div style="font-size: 16px; color: #8b949e; margin-top: 10px;">
            Enter a ticker symbol in the sidebar and click Analyze to get started.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# Process data
df = st.session_state.stock_data.copy()
df = add_moving_averages(df)
df = add_rsi(df)
df = add_bollinger_bands(df)

info = st.session_state.stock_info
price_data = st.session_state.price_data

# ─── Header ──────────────────────────────────────────────────────────────────
render_price_card(ticker, price_data, info.get("name", ticker))

# ─── Tabs ────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["📊 Chart", "📋 Fundamentals", "⚖️ Compare", "🏢 About"])

with tab1:
    st.plotly_chart(
        candlestick_chart(df, ticker, show_ma=show_ma, show_bb=show_bb),
        use_container_width=True
    )
    if show_rsi and "RSI" in df.columns:
        st.markdown("#### RSI (14)")
        st.plotly_chart(rsi_chart(df), use_container_width=True)

with tab2:
    st.markdown("#### Key Fundamentals")
    render_info_cards(info)
    st.markdown("#### Historical Data (Last 10 rows)")
    display_df = df[["Open", "High", "Low", "Close", "Volume"]].tail(10).copy()
    display_df = display_df.round(2)
    display_df.index = display_df.index.strftime("%Y-%m-%d")
    st.dataframe(
        display_df.style.background_gradient(subset=["Close"], cmap="RdYlGn"),
        use_container_width=True
    )

with tab3:
    st.markdown("#### Normalized Return Comparison")
    if compare_input.strip():
        tickers_to_compare = [t.strip().upper() for t in compare_input.split(",") if t.strip()]
        tickers_to_compare = [ticker] + [t for t in tickers_to_compare if t != ticker]
        compare_data = {}
        for t in tickers_to_compare[:5]:
            try:
                with st.spinner(f"Fetching {t}..."):
                    compare_data[t] = get_stock_data(t, period=period)
            except:
                st.warning(f"Could not load {t}")
        if compare_data:
            st.plotly_chart(comparison_chart(compare_data), use_container_width=True)
    else:
        st.info("Enter ticker symbols in the sidebar's Compare section (e.g. MSFT, GOOGL) to compare performance.")

with tab4:
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"#### About {info.get('name', ticker)}")
        st.markdown(f"""
        <div style="background: #161b22; border: 1px solid #30363d; border-radius: 10px; padding: 20px; line-height: 1.8; color: #c9d1d9; font-size: 14px;">
            {info.get('description', 'No description available.')}
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("#### Quick Facts")
        facts = {
            "Industry": info.get("industry", "N/A"),
            "Sector": info.get("sector", "N/A"),
            "Currency": info.get("currency", "USD"),
        }
        for k, v in facts.items():
            st.markdown(f"""
            <div style="background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 12px 16px; margin-bottom: 10px;">
                <div style="font-size: 11px; color: #8b949e; text-transform: uppercase; letter-spacing: 1px;">{k}</div>
                <div style="font-size: 15px; font-weight: 600; color: #e6edf3; margin-top: 3px;">{v}</div>
            </div>
            """, unsafe_allow_html=True)
