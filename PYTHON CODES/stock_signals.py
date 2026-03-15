import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# List of NSE stocks to analyze
stocks = ["TCS.NS", "INFY.NS", "ITC.NS", "RELIANCE.NS", "HDFCBANK.NS"]

# Function to fetch data and analyze buy/sell signals
def analyze_stock(symbol):
    data = yf.download(symbol, period="3mo", interval="1d")
    
    if data is None or data.empty:
        print(f"Failed to fetch data for {symbol}")
        return
    
    # Calculate Moving Averages
    data["SMA_20"] = data["Close"].rolling(window=20).mean()
    data["SMA_50"] = data["Close"].rolling(window=50).mean()

    # Generate Buy/Sell signals
    data["Signal"] = np.where(data["SMA_20"] > data["SMA_50"], "BUY", "SELL")
    
    latest_signal = data["Signal"].iloc[-1]
    latest_price = data["Close"].iloc[-1]

    print(f"{symbol} - Last Price: ₹{latest_price:.2f} - Signal: {latest_signal}")

    # Plotting
    plt.figure(figsize=(10, 5))
    plt.plot(data["Close"], label="Close Price", color="blue")
    plt.plot(data["SMA_20"], label="SMA 20", color="red")
    plt.plot(data["SMA_50"], label="SMA 50", color="green")
    plt.title(f"{symbol} Stock Buy/Sell Signals")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.legend()
    plt.grid()
    plt.show()

# Run analysis for all stocks
for stock in stocks:
    analyze_stock(stock)
