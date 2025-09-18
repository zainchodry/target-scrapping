import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import pandas as pd
import random
import time


options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)

data = {
    "title":[],
    "price":[],
    "brand":[],
    "review":[],
    "sales":[]
}

try:
    url = "https://www.target.com/b/apple/-/N-5y3ej"
    print("Opening Target Website.....!")

    driver.get(url)

    time.sleep(random.uniform(1,6))

    soup = BeautifulSoup(driver.page_source,"html.parser")

    products = soup.select("div.styles_productCardVariantDefault__CggK9")

    for product in products:
        totla_sales = product.select_one("span.h-text-md")
        titles = product.select_one("div.styles_ndsTruncate__GRSDE")
        prices = product.select_one("span.sc-67b4d80d-3.dCgssf.h-text-bold.h-text-lg.h-margin-r-tiny.h-text-nowrap")
        brands = product.select_one("a.styles_ndsLink__GUaai.styles_onLight__QKcK7.styles_invertDecorate__Vx5Wz.h-text-grayDark")
        reviews = product.select_one("span.styles_count__8KRt3.styles_xsCount__hjzBy")

        title = titles.get_text(strip=True) if titles else "N/A"
        price = prices.get_text(strip=True) if prices else "N/A"
        brand = brands.get_text(strip=True) if brands else "N/A"
        review = reviews.get_text(strip=True) if reviews else "N/A"
        sales = totla_sales.get_text(strip=True) if totla_sales else "N/A"



        data["title"].append(title)
        data["price"].append(price)
        data["brand"].append(brand)
        data["review"].append(review)
        data["sales"].append(totla_sales)


        print(f"Title : {title}")
        print(f"Price : {price}")
        print(f"Brand : {brand}")
        print(f"Review : {review}")
        print(f"Sales : {sales}")


    df = pd.DataFrame(data)
    df.to_csv("target.csv", index = False)
    df.to_excel("target.xlsx", index = False)


except Exception as e:
    print(f"An Exception Will Occured {e}")

finally:
    driver.quit()


