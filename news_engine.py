import feedparser
import requests
import re

from datetime import datetime
from email.utils import parsedate_to_datetime


# ---------------------------------
# 1. NEWS CATEGORIES
# ---------------------------------

NEWS_CATEGORIES = {

    "Indian Economy": "India economy GDP inflation unemployment",

    "RBI & Banking": "RBI India repo rate banking monetary policy",

    "Stock Market": "Indian stock market NSE Nifty Sensex",

    "Government Policies": "India Union Budget taxation government policy",

    "International Economy": "US Federal Reserve crude oil global economy India",

    "Corporate News": "Indian companies corporate earnings business news"

}


# ---------------------------------
# 2. CBSE SYLLABUS MAPPING
# ---------------------------------

def get_economics_connection(title):

    text = title.lower()

    if any(word in text for word in
           ["repo rate", "rbi", "banking", "interest rate"]):

        return {
            "class": "Class 12",
            "chapter": "Money and Banking",
            "concept": "Monetary Policy, Repo Rate and Credit Control"
        }

    elif any(word in text for word in
             ["gdp", "economic growth", "national income"]):

        return {
            "class": "Class 12",
            "chapter": "National Income and Related Aggregates",
            "concept": "GDP, National Income and Economic Growth"
        }

    elif any(word in text for word in
             ["inflation", "prices", "cpi", "wpi"]):

        return {
            "class": "Class 11",
            "chapter": "Index Numbers",
            "concept": "Price Indices and Inflation Measurement"
        }

    elif any(word in text for word in
             ["rupee", "dollar", "forex", "exchange rate"]):

        return {
            "class": "Class 12",
            "chapter": "Determination of Income and Employment / Balance of Payments",
            "concept": "Foreign Exchange and Exchange Rate"
        }

    elif any(word in text for word in
             ["export", "import", "trade"]):

        return {
            "class": "Class 12",
            "chapter": "Balance of Payments",
            "concept": "International Trade and Foreign Exchange"
        }

    elif any(word in text for word in
             ["employment", "unemployment", "jobs"]):

        return {
            "class": "Class 12",
            "chapter": "Employment: Growth, Informalisation and Other Issues",
            "concept": "Employment and Unemployment"
        }

    elif any(word in text for word in
             ["stock", "shares", "sensex", "nifty", "market"]):

        return {
            "class": "Class 11",
            "chapter": "Statistics for Economics",
            "concept": "Percentage Changes, Index Numbers and Data Analysis"
        }

    elif any(word in text for word in
             ["budget", "tax", "subsidy", "fiscal deficit"]):

        return {
            "class": "Class 12",
            "chapter": "Government Budget and the Economy",
            "concept": "Government Revenue and Expenditure"
        }

    else:

        return {
            "class": "Class 11 & 12",
            "chapter": "Indian Economic Development",
            "concept": "Economic Developments and Their Impact"
        }


# ---------------------------------
# 3. FETCH NEWS FROM RSS
# ---------------------------------

def get_learning_content(title):

    text = title.lower()

    if any(word in text for word in ["repo rate", "rbi", "interest rate"]):

        return {
            "simple_explanation": (
                "This news is related to the Reserve Bank of India's "
                "monetary policy or banking system. The RBI uses "
                "different tools to influence borrowing, lending "
                "and money supply in the economy."
            ),

            "economic_analysis": (
                "Changes in interest rates can influence the cost "
                "of loans, consumption, investment and inflation. "
                "The overall effect depends on economic conditions."
            ),

            "real_world_impact": (
                "Changes in interest rates may affect home loans, "
                "business loans, savings and spending decisions."
            ),

            "question": "What is the main purpose of monetary policy?",

            "options": [
                "To influence money supply and credit conditions",
                "To decide the income tax of every citizen",
                "To control the population",
                "To decide the prices of all goods directly"
            ],

            "correct_answer": 0,

            "answer_explanation": (
                "Monetary policy uses tools such as policy interest "
                "rates to influence money supply, credit and inflation."
            )
        }

    elif any(word in text for word in ["inflation", "prices", "cpi", "wpi"]):

        return {
            "simple_explanation": (
                "Inflation means a general increase in the prices "
                "of goods and services over time. When inflation "
                "rises, the purchasing power of money generally falls."
            ),

            "economic_analysis": (
                "Inflation can arise due to higher demand, rising "
                "production costs or other supply-side factors. "
                "It affects consumers, producers and economic policy."
            ),

            "real_world_impact": (
                "Households may need to spend more money on food, "
                "transport, housing and other everyday necessities."
            ),

            "question": "What happens to the purchasing power of money when prices generally rise?",

            "options": [
                "It increases",
                "It decreases",
                "It always remains unchanged",
                "It becomes zero immediately"
            ],

            "correct_answer": 1,

            "answer_explanation": (
                "When prices rise, the same amount of money buys "
                "fewer goods and services."
            )
        }

    elif any(word in text for word in ["gdp", "economic growth", "national income"]):

        return {
            "simple_explanation": (
                "GDP measures the monetary value of final goods "
                "and services produced within a country's domestic "
                "territory during a particular period."
            ),

            "economic_analysis": (
                "GDP growth is an important indicator of economic "
                "performance. It can reflect changes in consumption, "
                "investment, government expenditure and net exports."
            ),

            "real_world_impact": (
                "Economic growth can create opportunities for "
                "businesses and employment, although its benefits "
                "may not be equally distributed."
            ),

            "question": "What does GDP measure?",

            "options": [
                "Total population of a country",
                "Value of final goods and services produced domestically",
                "Total money printed by the RBI",
                "Only the income earned by the government"
            ],

            "correct_answer": 1,

            "answer_explanation": (
                "GDP measures the value of final goods and services "
                "produced within the domestic territory of a country."
            )
        }

    elif any(word in text for word in ["budget", "tax", "subsidy", "fiscal deficit"]):

        return {
            "simple_explanation": (
                "Government budget news concerns government revenue "
                "and expenditure. Revenue can come from taxes and "
                "other sources, while expenditure includes public "
                "services and development programmes."
            ),

            "economic_analysis": (
                "Government spending and taxation influence aggregate "
                "demand, resource allocation and economic activity."
            ),

            "real_world_impact": (
                "Budget decisions can affect taxpayers, students, "
                "farmers, businesses and people using public services."
            ),

            "question": "What is a fiscal deficit?",

            "options": [
                "When government expenditure exceeds its receipts excluding borrowings",
                "When exports exceed imports",
                "When the RBI reduces interest rates",
                "When household savings increase"
            ],

            "correct_answer": 0,

            "answer_explanation": (
                "Fiscal deficit is the excess of total government "
                "expenditure over total receipts excluding borrowings."
            )
        }

    else:

        return {
            "simple_explanation": (
                "This news reports a development in the economy, "
                "financial markets or business environment. Read "
                "the original report to understand the specific event."
            ),

            "economic_analysis": (
                "Economic developments can influence consumers, "
                "producers, investors and government decisions. "
                "The exact effect depends on the nature of the event."
            ),

            "real_world_impact": (
                "The development may affect business decisions, "
                "employment, prices or financial markets."
            ),

            "question": "Why is it important to study economic news?",

            "options": [
                "To understand real-world economic developments",
                "To memorise company names only",
                "To avoid studying economic concepts",
                "To predict every market movement with certainty"
            ],

            "correct_answer": 0,

            "answer_explanation": (
                "Economic news helps us connect theoretical "
                "economic concepts with real-world developments."
            )
        }


def fetch_news():

    all_news = []

    for category, query in NEWS_CATEGORIES.items():

        url = (
            "https://news.google.com/rss/search?q="
            + requests.utils.quote(query)
            + "&hl=en-IN&gl=IN&ceid=IN:en"
        )

        try:

            response = requests.get(

                url,

                timeout=15,

                headers={
                    "User-Agent": "Mozilla/5.0"
                }

            )

            response.raise_for_status()

            feed = feedparser.parse(response.content)

            for entry in feed.entries[:6]:

                title = entry.get("title", "No headline")

                summary = entry.get("summary", "")

                # Remove HTML tags from RSS descriptions

                summary = re.sub(
                    r"<[^>]+>",
                    "",
                    summary
                )

                summary = summary.strip()

                # Source information

                source = entry.get("source", {})

                source_name = source.get(
                    "title",
                    "Google News"
                )

                # Publication date

                published = entry.get(
                    "published",
                    "Date unavailable"
                )

                try:

                    date_object = parsedate_to_datetime(published)

                    published = date_object.strftime(
                        "%d %b %Y"
                    )

                except Exception:

                    pass

                # Connect news with CBSE syllabus

                economics = get_economics_connection(title)

                learning = get_learning_content(title)

                all_news.append({ 

                    "title": title,

                    "summary": summary,

                    "source": source_name,

                    "date": published,

                    "link": entry.get("link", "#"),

                    "category": category,

                    "class": economics["class"],

                    "chapter": economics["chapter"],
    
                    "concept": economics["concept"], 
                    "simple_explanation": learning["simple_explanation"],
                    "economic_analysis": learning["economic_analysis"],
                    "real_world_impact": learning["real_world_impact"],
                    "question": learning["question"],
                    "options": learning["options"],
                    "correct_answer": learning["correct_answer"],
                    "answer_explanation": learning["answer_explanation"]   
                })

        except Exception as e:

            print(
                f"Error fetching {category}: {e}"
            )

    return all_news