import yfinance as yf
import matplotlib.pyplot as plt

# Get ITC stock data for the last 6 months
itc_stock = yf.Ticker("ITC.NS")
data = itc_stock.history(period="6mo")

# Plot stock price trend
plt.figure(figsize=(10, 5))
plt.plot(data.index, data["Close"], label="ITC Closing Price", color="green")
plt.xlabel("Date")
plt.ylabel("Stock Price (INR)")
plt.title("ITC Stock Price Trend (Last 6 Months)")
plt.legend()
plt.grid()
plt.show()
 import yfinance as yf
import time

while True:
    stock = yf.Ticker("ITC.NS")
    latest_price = stock.history(period="1d")["Close"].iloc[-1]
    print(f"ITC Stock Price: ₹{latest_price:.2f}")
    
    time.sleep(10)  # Refresh price every 10 seconds
input tax: 30
x color 02
train_test_split 879 @ refresh


