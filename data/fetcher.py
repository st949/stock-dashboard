import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta


def get_stock_data(ticker: str, period: str = "6mo", interval: str = "1d") -> pd.DataFrame:
    """Fetch historical stock data using yfinance."""
    try:
        stock = yf.Ticker(ticker)
        df = stock.history(period=period, interval=interval)
        df.index = pd.to_datetime(df.index)
        df.index = df.index.tz_localize(None)
        return df
    except Exception as e:
        raise ValueError(f"Could not fetch data for {ticker}: {e}")


def get_stock_info(ticker: str) -> dict:
    """Fetch stock metadata and company info."""
    try:
        stock = yf.Ticker(ticker)
        info = stock.info
        return {
            "name": info.get("longName", ticker),
            "sector": info.get("sector", "N/A"),
            "industry": info.get("industry", "N/A"),
            "market_cap": info.get("marketCap", 0),
            "pe_ratio": info.get("trailingPE", 0),
            "52w_high": info.get("fiftyTwoWeekHigh", 0),
            "52w_low": info.get("fiftyTwoWeekLow", 0),
            "avg_volume": info.get("averageVolume", 0),
            "dividend_yield": info.get("dividendYield", 0),
            "beta": info.get("beta", 0),
            "currency": info.get("currency", "USD"),
            "description": info.get("longBusinessSummary", "No description available."),
        }
    except Exception as e:
        return {"name": ticker, "sector": "N/A", "industry": "N/A"}


def get_current_price(ticker: str) -> dict:
    """Fetch the latest price and daily change."""
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="2d")
        if len(hist) < 2:
            hist = stock.history(period="5d")

        current = hist["Close"].iloc[-1]
        prev = hist["Close"].iloc[-2]
        change = current - prev
        pct_change = (change / prev) * 100

        return {
            "price": round(current, 2),
            "change": round(change, 2),
            "pct_change": round(pct_change, 2),
            "volume": int(hist["Volume"].iloc[-1]),
            "high": round(hist["High"].iloc[-1], 2),
            "low": round(hist["Low"].iloc[-1], 2),
            "open": round(hist["Open"].iloc[-1], 2),
        }
    except Exception as e:
        raise ValueError(f"Could not fetch current price for {ticker}: {e}")


def add_moving_averages(df: pd.DataFrame) -> pd.DataFrame:
    """Add MA20, MA50, MA200 to dataframe."""
    df = df.copy()
    df["MA20"] = df["Close"].rolling(window=20).mean()
    df["MA50"] = df["Close"].rolling(window=50).mean()
    df["MA200"] = df["Close"].rolling(window=200).mean()
    return df


def add_rsi(df: pd.DataFrame, window: int = 14) -> pd.DataFrame:
    """Calculate RSI indicator."""
    df = df.copy()
    delta = df["Close"].diff()
    gain = delta.where(delta > 0, 0).rolling(window=window).mean()
    loss = -delta.where(delta < 0, 0).rolling(window=window).mean()
    rs = gain / loss
    df["RSI"] = 100 - (100 / (1 + rs))
    return df


def add_bollinger_bands(df: pd.DataFrame, window: int = 20) -> pd.DataFrame:
    """Add Bollinger Bands to dataframe."""
    df = df.copy()
    df["BB_Mid"] = df["Close"].rolling(window=window).mean()
    std = df["Close"].rolling(window=window).std()
    df["BB_Upper"] = df["BB_Mid"] + (std * 2)
    df["BB_Lower"] = df["BB_Mid"] - (std * 2)
    return df
