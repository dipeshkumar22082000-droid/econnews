from news_engine import fetch_news


news = fetch_news()


print("\nTOTAL NEWS:", len(news))


for item in news[:10]:

    print("\n-----------------------------")

    print("HEADLINE:", item["title"])

    print("CATEGORY:", item["category"])

    print("SOURCE:", item["source"])

    print("DATE:", item["date"])

    print("CLASS:", item["class"])

    print("CHAPTER:", item["chapter"])

    print("CONCEPT:", item["concept"])

    print("LINK:", item["link"])