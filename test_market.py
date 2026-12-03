import yfinance as yf

# Indian stock market indices

symbols = {
    "NIFTY 50": "^NSEI",
    "SENSEX": "^BSESN",
    "BANK NIFTY": "^NSEBANK",
    "USD/INR": "INR=X"
}

# Fetch market information

for name, symbol in symbols.items():

    print("\n----------------------------")

    print("Market:", name)

    stock = yf.Ticker(symbol)

    data = stock.history(period="5d", interval="1d")

    if data.empty:

        print("Data not available")

        continue

    latest_price = data["Close"].iloc[-1]

    print("Latest available price:", round(latest_price, 2))

    if len(data) >= 2:

        previous_price = data["Close"].iloc[-2]

        change = latest_price - previous_price

        percentage_change = (change / previous_price) * 100

        print("Change:", round(change, 2))

        print("Percentage Change:", round(percentage_change, 2), "%")