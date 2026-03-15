import yfinance as yf
import matplotlib.pyplot as plt

# Download ITC stock data for last 6 months
itc = yf.download("ITC.NS", period="6mo")

if itc is None or itc.empty:
    print("Failed to fetch ITC stock data")
    exit()

# Plot closing price
plt.figure()
plt.plot(itc.index, itc["Close"])
plt.title("ITC Ltd Share Price – Last 6 Months")
plt.xlabel("Date")
plt.ylabel("Price (INR)")
plt.grid(True)

plt.show()

