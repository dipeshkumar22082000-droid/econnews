from flask import Flask, render_template, request
import yfinance as yf
import plotly.graph_objects as go
from news_engine import fetch_news


app = Flask(__name__)


# --------------------------------
# 1. MARKET INDICES
# --------------------------------

MARKET_SYMBOLS = {

    "NIFTY 50": "^NSEI",
    "SENSEX": "^BSESN",
    "BANK NIFTY": "^NSEBANK",
    "USD/INR": "INR=X"

}


# --------------------------------
# 2. COMPANY WATCHLIST
# --------------------------------

COMPANIES = {

    "Reliance Industries": {
        "symbol": "RELIANCE.NS",
        "sector": "Energy and Retail"
    },

    "TCS": {
        "symbol": "TCS.NS",
        "sector": "Information Technology"
    },

    "Infosys": {
        "symbol": "INFY.NS",
        "sector": "Information Technology"
    },

    "HDFC Bank": {
        "symbol": "HDFCBANK.NS",
        "sector": "Banking"
    },

    "ICICI Bank": {
        "symbol": "ICICIBANK.NS",
        "sector": "Banking"
    },

    "ITC": {
        "symbol": "ITC.NS",
        "sector": "FMCG"
    },

    "SBI": {
        "symbol": "SBIN.NS",
        "sector": "Banking"
    },

    "Wipro": {
        "symbol": "WIPRO.NS",
        "sector": "Information Technology"
    },

    "Larsen & Toubro": {
        "symbol": "LT.NS",
        "sector": "Infrastructure"
    },

    "Maruti Suzuki": {
        "symbol": "MARUTI.NS",
        "sector": "Automobile"
    },

    "Bharti Airtel": {
        "symbol": "BHARTIARTL.NS",
        "sector": "Telecommunications"
    },

    "Sun Pharma": {
        "symbol": "SUNPHARMA.NS",
        "sector": "Pharmaceuticals"
    },

    "Axis Bank": {
        "symbol": "AXISBANK.NS",
        "sector": "Banking"
    },

    "Hindustan Unilever": {
        "symbol": "HINDUNILVR.NS",
        "sector": "FMCG"
    },

    "Tata Motors": {
        "symbol": "TATAMOTORS.NS",
        "sector": "Automobile"
    }

}


# --------------------------------
# 3. MARKET DATA
# --------------------------------

def get_market_data():

    market_data = []

    for name, symbol in MARKET_SYMBOLS.items():

        try:

            stock = yf.Ticker(symbol)

            data = stock.history(period="5d")

            if data.empty:
                raise ValueError("No data available")

            latest = float(data["Close"].iloc[-1])

            latest_date = data.index[-1]

            if len(data) >= 2:

                previous = float(data["Close"].iloc[-2])

                percentage = (
                    (latest - previous) / previous
                ) * 100

            else:

                percentage = 0

            status = "positive" if percentage >= 0 else "negative"

            arrow = "↑" if percentage >= 0 else "↓"

            market_data.append({

                "name": name,

                "value": f"{latest:,.2f}",

                "change": f"{arrow} {abs(percentage):.2f}%",

                "status": status,

                "as_of": latest_date.strftime("%d %b %Y")

            })

        except Exception as e:

            print(f"Error fetching {name}: {e}")

            market_data.append({

                "name": name,

                "value": "Unavailable",

                "change": "Data unavailable",

                "status": "neutral",

                "as_of": "Not available"

            })

    return market_data


# --------------------------------
# 4. TOP GAINERS AND LOSERS
# --------------------------------

def get_stock_movers():

    stocks = []

    for company, details in COMPANIES.items():

        try:

            stock = yf.Ticker(details["symbol"])

            data = stock.history(period="5d")

            if len(data) < 2:
                continue

            latest = float(data["Close"].iloc[-1])

            previous = float(data["Close"].iloc[-2])

            percentage = (
                (latest - previous) / previous
            ) * 100

            stocks.append({

                "name": company,

                "symbol": details["symbol"],

                "price": f"₹{latest:,.2f}",

                "change": round(percentage, 2)

            })

        except Exception as e:

            print(f"Error fetching {company}: {e}")

    gainers = sorted(
        stocks,
        key=lambda x: x["change"],
        reverse=True
    )[:5]

    losers = sorted(
        stocks,
        key=lambda x: x["change"]
    )[:5]

    return gainers, losers


# --------------------------------
# 5. HOMEPAGE
# --------------------------------

@app.route("/")
def home():
    market_data = get_market_data()
    gainers, losers = get_stock_movers()

    return render_template(
        "index.html",
        market_data=market_data,
        gainers=gainers,
        losers=losers
    )


@app.route("/news")
def financial_news():

    news = fetch_news()

    categories = [
        "All News",
        "Indian Economy",
        "RBI & Banking",
        "Stock Market",
        "Government Policies",
        "International Economy",
        "Corporate News"
    ]

    selected_category = request.args.get("category", "All News")

    if selected_category in categories and selected_category != "All News":
        news = [
            item for item in news
            if item["category"] == selected_category
        ]

    return render_template(
        "news.html",
        news=news,
        categories=categories,
        selected_category=selected_category
    )


# --------------------------------
# 6. INDIVIDUAL STOCK ANALYSIS
# --------------------------------

@app.route("/stock")

def stock_analysis():

    company = request.args.get("company")

    if company not in COMPANIES:

        return render_template(

            "stock.html",

            error="Please select a valid company.",

            companies=COMPANIES,

            company=None

        )

    details = COMPANIES[company]

    symbol = details["symbol"]

    try:

        stock = yf.Ticker(symbol)

        # One-year historical data

        history = stock.history(period="1y")

        if history.empty:

            raise ValueError("Historical data unavailable")

        latest_price = float(history["Close"].iloc[-1])

        previous_price = float(history["Close"].iloc[-2])

        percentage = (
            (latest_price - previous_price) / previous_price
        ) * 100

        # Create interactive graph

        figure = go.Figure()

        figure.add_trace(

            go.Scatter(

                x=history.index,

                y=history["Close"],

                mode="lines",

                name="Closing Price",

                line=dict(

                    color="#0284c7",

                    width=2

                )

            )

        )

        figure.update_layout(

            title=f"{company} - Historical Share Price",

            xaxis_title="Date",

            yaxis_title="Share Price (₹)",

            template="plotly_white",

            height=450,

            hovermode="x unified"

        )

        chart_html = figure.to_html(

            full_html=False,

            include_plotlyjs="cdn"

        )

        stock_data = {

            "name": company,

            "symbol": symbol,

            "sector": details["sector"],

            "price": f"₹{latest_price:,.2f}",

            "change": round(percentage, 2),

            "date": history.index[-1].strftime("%d %b %Y")

        }

        return render_template(

            "stock.html",

            companies=COMPANIES,

            company=company,

            stock_data=stock_data,

            chart_html=chart_html,

            error=None

        )

    except Exception as e:

        print("Stock analysis error:", e)

        return render_template(

            "stock.html",

            companies=COMPANIES,

            company=company,

            stock_data=None,

            chart_html=None,

            error="Unable to retrieve stock information. Please try again later."

        )


# --------------------------------
# 7. RUN WEBSITE
# --------------------------------

if __name__ == "__main__":

    app.run(debug=True)