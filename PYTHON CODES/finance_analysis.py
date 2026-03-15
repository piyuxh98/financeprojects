import pandas as pd

def calculate_tax(income):
    """Function to calculate tax based on income."""
    if income <= 50000:
        tax_rate = 0.1  # 10%
    elif income <= 100000:
        tax_rate = 0.2  # 20%
    else:
        tax_rate = 0.3  # 30%
    return income * tax_rate

# Sample data for multiple people
data = {'Person': ['Alice', 'Bob', 'Charlie'],
        'Income': [40000, 75000, 120000]}

# Convert to DataFrame
df = pd.DataFrame(data)
df['Tax Payable'] = df['Income'].apply(calculate_tax)

# Save to Excel
df.to_excel("tax_report.xlsx", index=False)

# Print Results
print("Income Tax Calculation:")
print(df)
import matplotlib.pyplot as plt

# Sample financial data
financials = {'Year': [2021, 2022, 2023],
              'Revenue': [500000, 600000, 750000],
              'Expenses': [200000, 250000, 300000]}

# Convert to DataFrame
df_financials = pd.DataFrame(financials)
df_financials['Net Profit'] = df_financials['Revenue'] - df_financials['Expenses']

# Print financial data
print("\nFinancial Statement Analysis:")
print(df_financials)

# Plot profit trend
plt.plot(df_financials['Year'], df_financials['Net Profit'], marker='o', linestyle='-', color='g', label="Net Profit")
plt.xlabel("Year")
plt.ylabel("Net Profit ($)")
plt.title("Net Profit Trend Over Years")
plt.legend()
plt.grid()
plt.show()
import yfinance as yf
import matplotlib.pyplot as plt

def fetch_stock_data(stock_symbol):
    """Fetches stock market data for a given stock."""
    stock = yf.Ticker(stock_symbol)
    data = stock.history(period="1mo")  # Get 1 month of stock data

    if data.empty:
        print(f"\nNo data found for {stock_symbol}. Check the stock symbol.")
        return

    print(f"\nStock Market Data for {stock_symbol}:")
    print(data.tail())  # Show last few days of data

    # Plot Closing Prices
    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data['Close'], label="Closing Price", color='b')
    plt.xlabel("Date")
    plt.ylabel("Stock Price ($)")
    plt.title(f"{stock_symbol} Stock Price Trend")
    plt.legend()
    plt.grid()
    plt.show()

# Fetch stock data for Apple Inc.
fetch_stock_data("AAPL")
