import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd


DARK_BG = "#0d1117"
CARD_BG = "#161b22"
ACCENT = "#00d4aa"
RED = "#ff4d6d"
GREEN = "#00d4aa"
GRID_COLOR = "#21262d"
TEXT_COLOR = "#c9d1d9"
SECONDARY_TEXT = "#8b949e"


def candlestick_chart(df: pd.DataFrame, ticker: str, show_ma: bool = True, show_bb: bool = False) -> go.Figure:
    """Render a candlestick chart with optional overlays."""
    fig = make_subplots(
        rows=2, cols=1,
        shared_xaxes=True,
        vertical_spacing=0.03,
        row_heights=[0.75, 0.25]
    )

    # Candlestick
    fig.add_trace(go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        name=ticker,
        increasing_line_color=GREEN,
        decreasing_line_color=RED,
        increasing_fillcolor=GREEN,
        decreasing_fillcolor=RED,
    ), row=1, col=1)

    # Moving averages
    if show_ma and "MA20" in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df["MA20"], name="MA20",
                                  line=dict(color="#f8c846", width=1.2), opacity=0.85), row=1, col=1)
    if show_ma and "MA50" in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df["MA50"], name="MA50",
                                  line=dict(color="#7b68ee", width=1.2), opacity=0.85), row=1, col=1)
    if show_ma and "MA200" in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df["MA200"], name="MA200",
                                  line=dict(color="#ff9f43", width=1.2), opacity=0.85), row=1, col=1)

    # Bollinger Bands
    if show_bb and "BB_Upper" in df.columns:
        fig.add_trace(go.Scatter(x=df.index, y=df["BB_Upper"], name="BB Upper",
                                  line=dict(color="#a29bfe", width=1, dash="dot"), opacity=0.7), row=1, col=1)
        fig.add_trace(go.Scatter(x=df.index, y=df["BB_Lower"], name="BB Lower",
                                  line=dict(color="#a29bfe", width=1, dash="dot"),
                                  fill="tonexty", fillcolor="rgba(162,155,254,0.06)", opacity=0.7), row=1, col=1)

    # Volume bars
    colors = [GREEN if c >= o else RED for c, o in zip(df["Close"], df["Open"])]
    fig.add_trace(go.Bar(
        x=df.index, y=df["Volume"],
        name="Volume",
        marker_color=colors,
        marker_opacity=0.6,
    ), row=2, col=1)

    fig.update_layout(
        paper_bgcolor=DARK_BG,
        plot_bgcolor=CARD_BG,
        font=dict(color=TEXT_COLOR, family="monospace"),
        xaxis_rangeslider_visible=False,
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
        margin=dict(l=0, r=0, t=10, b=0),
        height=520,
    )
    fig.update_xaxes(gridcolor=GRID_COLOR, showgrid=True, zeroline=False)
    fig.update_yaxes(gridcolor=GRID_COLOR, showgrid=True, zeroline=False)
    return fig


def rsi_chart(df: pd.DataFrame) -> go.Figure:
    """Render RSI indicator chart."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df.index, y=df["RSI"],
        name="RSI",
        line=dict(color=ACCENT, width=1.5),
        fill="tozeroy",
        fillcolor="rgba(0,212,170,0.08)"
    ))
    fig.add_hline(y=70, line=dict(color=RED, dash="dash", width=1), annotation_text="Overbought (70)")
    fig.add_hline(y=30, line=dict(color=GREEN, dash="dash", width=1), annotation_text="Oversold (30)")

    fig.update_layout(
        paper_bgcolor=DARK_BG,
        plot_bgcolor=CARD_BG,
        font=dict(color=TEXT_COLOR, family="monospace"),
        margin=dict(l=0, r=0, t=10, b=0),
        height=200,
        yaxis=dict(range=[0, 100]),
        showlegend=False,
    )
    fig.update_xaxes(gridcolor=GRID_COLOR)
    fig.update_yaxes(gridcolor=GRID_COLOR)
    return fig


def comparison_chart(data_dict: dict) -> go.Figure:
    """Render normalized comparison chart for multiple tickers."""
    fig = go.Figure()
    colors = [ACCENT, "#f8c846", "#7b68ee", "#ff9f43", "#ff4d6d"]

    for i, (ticker, df) in enumerate(data_dict.items()):
        normalized = (df["Close"] / df["Close"].iloc[0] - 1) * 100
        fig.add_trace(go.Scatter(
            x=df.index,
            y=normalized,
            name=ticker,
            line=dict(color=colors[i % len(colors)], width=2),
        ))

    fig.add_hline(y=0, line=dict(color=SECONDARY_TEXT, dash="dot", width=1))

    fig.update_layout(
        paper_bgcolor=DARK_BG,
        plot_bgcolor=CARD_BG,
        font=dict(color=TEXT_COLOR, family="monospace"),
        margin=dict(l=0, r=0, t=10, b=0),
        height=380,
        yaxis_title="% Return",
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(gridcolor=GRID_COLOR)
    fig.update_yaxes(gridcolor=GRID_COLOR)
    return fig
