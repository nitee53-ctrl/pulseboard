"""Default market-data adapter. Replace these functions to use another broker."""

SYMBOLS = {
    "Nifty 50": [
        {"symbol": symbol, "label": label}
        for symbol, label in [
            ("^NSEI", "Nifty 50 Index"), ("^BSESN", "BSE Sensex"),
            ("ADANIENT.NS", "Adani Enterprises"), ("ADANIPORTS.NS", "Adani Ports"),
            ("APOLLOHOSP.NS", "Apollo Hospitals"), ("ASIANPAINT.NS", "Asian Paints"),
            ("AXISBANK.NS", "Axis Bank"), ("BAJAJ-AUTO.NS", "Bajaj Auto"),
            ("BAJFINANCE.NS", "Bajaj Finance"), ("BAJAJFINSV.NS", "Bajaj Finserv"),
            ("BEL.NS", "Bharat Electronics"), ("BHARTIARTL.NS", "Bharti Airtel"),
            ("CIPLA.NS", "Cipla"), ("COALINDIA.NS", "Coal India"),
            ("DRREDDY.NS", "Dr Reddys Labs"), ("EICHERMOT.NS", "Eicher Motors"),
            ("ETERNAL.NS", "Eternal"), ("GRASIM.NS", "Grasim Industries"),
            ("HCLTECH.NS", "HCL Technologies"), ("HDFCBANK.NS", "HDFC Bank"),
            ("HDFCLIFE.NS", "HDFC Life"), ("HEROMOTOCO.NS", "Hero MotoCorp"),
            ("HINDALCO.NS", "Hindalco"), ("HINDUNILVR.NS", "Hindustan Unilever"),
            ("ICICIBANK.NS", "ICICI Bank"), ("INDUSINDBK.NS", "IndusInd Bank"),
            ("INFY.NS", "Infosys"), ("ITC.NS", "ITC"), ("JIOFIN.NS", "Jio Financial"),
            ("JSWSTEEL.NS", "JSW Steel"), ("KOTAKBANK.NS", "Kotak Mahindra Bank"),
            ("LT.NS", "Larsen & Toubro"), ("M&M.NS", "Mahindra & Mahindra"),
            ("MARUTI.NS", "Maruti Suzuki"), ("MAXHEALTH.NS", "Max Healthcare"),
            ("NESTLEIND.NS", "Nestle India"), ("NTPC.NS", "NTPC"),
            ("ONGC.NS", "ONGC"), ("POWERGRID.NS", "Power Grid"),
            ("RELIANCE.NS", "Reliance Industries"), ("SBILIFE.NS", "SBI Life"),
            ("SHRIRAMFIN.NS", "Shriram Finance"), ("SBIN.NS", "State Bank of India"),
            ("SUNPHARMA.NS", "Sun Pharma"), ("TATACONSUM.NS", "Tata Consumer"),
            ("TATAMOTORS.NS", "Tata Motors"), ("TATASTEEL.NS", "Tata Steel"),
            ("TCS.NS", "Tata Consultancy Services"), ("TECHM.NS", "Tech Mahindra"),
            ("TITAN.NS", "Titan Company"), ("TRENT.NS", "Trent"),
            ("ULTRACEMCO.NS", "UltraTech Cement"), ("WIPRO.NS", "Wipro"),
        ]
    ],
    "India ETFs": [
        {"symbol": "RELIANCE.NS", "label": "Reliance Industries"},
        {"symbol": "TCS.NS", "label": "Tata Consultancy Services"},
        {"symbol": "HDFCBANK.NS", "label": "HDFC Bank"},
        {"symbol": "INFY.NS", "label": "Infosys"},
        {"symbol": "ICICIBANK.NS", "label": "ICICI Bank"},
        {"symbol": "HINDUNILVR.NS", "label": "Hindustan Unilever"},
        {"symbol": "ITC.NS", "label": "ITC"},
        {"symbol": "SBIN.NS", "label": "State Bank of India"},
        {"symbol": "BHARTIARTL.NS", "label": "Bharti Airtel"},
        {"symbol": "KOTAKBANK.NS", "label": "Kotak Mahindra Bank"},
        {"symbol": "LT.NS", "label": "Larsen & Toubro"},
        {"symbol": "AXISBANK.NS", "label": "Axis Bank"},
        {"symbol": "MARUTI.NS", "label": "Maruti Suzuki"},
        {"symbol": "TATAMOTORS.NS", "label": "Tata Motors"},
        {"symbol": "SUNPHARMA.NS", "label": "Sun Pharma"},
        {"symbol": "ADANIENT.NS", "label": "Adani Enterprises"},
        {"symbol": "NIFTYBEES.NS", "label": "Nifty BeES"},
    ],
    "Indian Commodities": [
        {"symbol": "GOLDBEES.NS", "label": "Gold BeES"},
        {"symbol": "SILVERBEES.NS", "label": "Silver BeES"},
        {"symbol": "ICICIPRULI.NS", "label": "ICICI Prudential Gold"},
        {"symbol": "^CRSLDX", "label": "CRISIL Commodity Index"},
    ],
    "Crypto": [
        {"symbol": "BTC", "label": "Bitcoin"},
        {"symbol": "ETH", "label": "Ethereum"},
        {"symbol": "SOL", "label": "Solana"},
        {"symbol": "HYPE", "label": "Hyperliquid"},
    ],
}


def get_symbols():
    return SYMBOLS


def get_history(symbol, interval="1d", period="6mo"):
    """Return chart-ready OHLC data. This is the broker swap point."""
    try:
        import yfinance as yf
    except ImportError as error:
        raise ValueError("Install yfinance to load Indian market data.") from error
    if symbol in {item["symbol"] for item in SYMBOLS["Crypto"]}:
        raise ValueError("Crypto history is loaded from Hyperliquid in the browser.")
    if interval not in {"1m", "5m", "15m", "1h", "1d", "1wk", "1mo"}:
        raise ValueError("Unsupported timeframe.")
    history = yf.download(symbol, period=period, interval=interval, auto_adjust=False, progress=False)
    if history.empty:
        raise ValueError("No data found for that symbol.")
    candles = []
    for timestamp, row in history.iterrows():
        def value(column):
            item = row[column]
            return item.iloc[0] if hasattr(item, "iloc") else item

        candles.append({
            "time": int(timestamp.timestamp()),
            "open": float(value("Open")),
            "high": float(value("High")),
            "low": float(value("Low")),
            "close": float(value("Close")),
        })
    return candles