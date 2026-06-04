# 📈 StockPulse — Real-Time Stock Market Dashboard

A production-grade, real-time stock market dashboard built with Python, Streamlit, and Plotly. Analyze any stock with interactive candlestick charts, technical indicators, and company fundamentals.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-red?style=flat-square&logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-5.20%2B-3F4F75?style=flat-square&logo=plotly)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## 🚀 Features

- **Live Price Data** — Real-time prices, daily change, volume via Yahoo Finance
- **Interactive Candlestick Chart** — With zoom, pan, and range selection
- **Technical Indicators** — Moving Averages (MA20, MA50, MA200), Bollinger Bands, RSI (14)
- **Company Fundamentals** — Market cap, P/E ratio, 52W high/low, beta, dividend yield
- **Multi-Stock Comparison** — Normalized % return chart for up to 5 tickers
- **Company Profile** — Description, sector, industry info
- **Dark Terminal Theme** — Professional trading terminal aesthetic

---

## 📁 Project Structure

```
stock-dashboard/
│
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .gitignore
├── README.md
│
├── data/
│   ├── __init__.py
│   └── fetcher.py          # yfinance data fetching & indicator logic
│
└── components/
    ├── __init__.py
    ├── charts.py           # Plotly chart components
    └── metrics.py          # Price cards & KPI metrics UI
```

---

## 🛠 Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/stock-dashboard.git
cd stock-dashboard
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📸 Usage

1. Enter a **ticker symbol** (e.g. `AAPL`, `TSLA`, `MSFT`) in the sidebar
2. Select a **time period** (1mo → 5y)
3. Toggle **indicators** (Moving Averages, Bollinger Bands, RSI)
4. Click **🚀 Analyze**
5. Use the **Compare** tab to benchmark multiple stocks side by side

---

## 🔧 Tech Stack

| Library | Purpose |
|---|---|
| `streamlit` | Web app framework & UI |
| `yfinance` | Yahoo Finance data API |
| `plotly` | Interactive charts |
| `pandas` | Data manipulation |

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

> Built with ❤️ using Python & Streamlit
