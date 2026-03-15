import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Step 1: Fetch ITC stock data
itc = yf.Ticker("ITC.NS")
data = itc.history(period="5y")  # Get last 5 years of stock data

# Step 2: Reset index to get Date as a column
data = data.reset_index()
data["Days"] = np.arange(len(data))  # Add a numerical "Days" column

# Step 3: Prepare features (X) and target (y)
X = data[["Days"]]  # Independent variable (number of days)
y = data["Close"]   # Dependent variable (closing price)

# Step 4: Split into training & testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.8, random_state=45)

# Step 5: Train the Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)  # Train the model

# Step 6: Predict the next day's stock price
next_day = np.array([[len(data)]])  # Predict for the next day
predicted_price = model.predict(next_day)[0]

# Step 7: Print the prediction
print(f"📈 Predicted ITC Stock Price for Tomorrow: ₹{predicted_price:.2f}")

# Step 8: Plot the trend with predictions
plt.figure(figsize=(10, 5))
plt.scatter(X, y, color="blue", label="Actual Prices")  # Actual stock prices
plt.plot(X, model.predict(X), color="red", label="Predicted Trend")  # Predicted trend
plt.scatter(next_day, predicted_price, color="green", label="Predicted Next Day Price", marker="X", s=200)
plt.xlabel("Days")
plt.ylabel("Stock Price (₹)")
plt.title("ITC Stock Price Prediction")
plt.legend()
plt.grid()
plt.show()
plt.tree()
plt.insert