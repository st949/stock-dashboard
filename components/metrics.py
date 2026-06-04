import streamlit as st


def format_large_number(n: float) -> str:
    """Format large numbers with B/M suffix."""
    if not n:
        return "N/A"
    if n >= 1_000_000_000:
        return f"${n / 1_000_000_000:.2f}B"
    if n >= 1_000_000:
        return f"${n / 1_000_000:.2f}M"
    return f"${n:,.0f}"


def render_price_card(ticker: str, price_data: dict, company_name: str):
    """Render the main price header card."""
    change = price_data["change"]
    pct = price_data["pct_change"]
    arrow = "▲" if change >= 0 else "▼"
    color = "#00d4aa" if change >= 0 else "#ff4d6d"

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #161b22 0%, #1c2128 100%);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 24px 28px;
        margin-bottom: 20px;
    ">
        <div style="font-size: 13px; color: #8b949e; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 6px;">
            {ticker.upper()} · {company_name}
        </div>
        <div style="display: flex; align-items: baseline; gap: 16px; flex-wrap: wrap;">
            <span style="font-size: 42px; font-weight: 700; color: #e6edf3; font-family: monospace;">
                ${price_data['price']:,.2f}
            </span>
            <span style="font-size: 20px; font-weight: 600; color: {color}; font-family: monospace;">
                {arrow} {abs(change):.2f} ({abs(pct):.2f}%)
            </span>
        </div>
        <div style="display: flex; gap: 28px; margin-top: 14px; flex-wrap: wrap;">
            <div><span style="color: #8b949e; font-size: 12px;">OPEN</span>
                 <div style="color: #c9d1d9; font-family: monospace;">${price_data['open']:,.2f}</div></div>
            <div><span style="color: #8b949e; font-size: 12px;">HIGH</span>
                 <div style="color: #00d4aa; font-family: monospace;">${price_data['high']:,.2f}</div></div>
            <div><span style="color: #8b949e; font-size: 12px;">LOW</span>
                 <div style="color: #ff4d6d; font-family: monospace;">${price_data['low']:,.2f}</div></div>
            <div><span style="color: #8b949e; font-size: 12px;">VOLUME</span>
                 <div style="color: #c9d1d9; font-family: monospace;">{price_data['volume']:,}</div></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_info_cards(info: dict):
    """Render a grid of company fundamental cards."""
    fields = [
        ("Market Cap", format_large_number(info.get("market_cap", 0))),
        ("P/E Ratio", f"{info.get('pe_ratio', 0):.2f}" if info.get("pe_ratio") else "N/A"),
        ("52W High", f"${info.get('52w_high', 0):,.2f}" if info.get("52w_high") else "N/A"),
        ("52W Low", f"${info.get('52w_low', 0):,.2f}" if info.get("52w_low") else "N/A"),
        ("Avg Volume", f"{info.get('avg_volume', 0):,}" if info.get("avg_volume") else "N/A"),
        ("Beta", f"{info.get('beta', 0):.2f}" if info.get("beta") else "N/A"),
        ("Dividend Yield", f"{info.get('dividend_yield', 0)*100:.2f}%" if info.get("dividend_yield") else "N/A"),
        ("Sector", info.get("sector", "N/A")),
    ]

    cols = st.columns(4)
    for i, (label, value) in enumerate(fields):
        with cols[i % 4]:
            st.markdown(f"""
            <div style="
                background: #161b22;
                border: 1px solid #30363d;
                border-radius: 8px;
                padding: 14px 16px;
                margin-bottom: 12px;
            ">
                <div style="font-size: 11px; color: #8b949e; letter-spacing: 1.5px; text-transform: uppercase;">{label}</div>
                <div style="font-size: 16px; font-weight: 600; color: #e6edf3; font-family: monospace; margin-top: 4px;">{value}</div>
            </div>
            """, unsafe_allow_html=True)
