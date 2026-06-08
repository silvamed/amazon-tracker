import os
import requests
import lxml
from bs4 import BeautifulSoup
import smtplib
from dotenv import load_dotenv

load_dotenv()

MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD")

url = "https://www.amazon.com.br/PlayStation-CFI-1214B01X-Console-PlayStation®5-Digital/dp/B0BNSR6S9Z/ref=sr_1_10"
headers = {
    "User-Agent": "OPR/105.0.0.0 (Edition std-1)",
    "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7"
}

response = requests.get(
    url=url,
    headers=headers)

soup = BeautifulSoup(response.text, "lxml")
price = float(soup.find(class_="a-price-whole").getText().split(",")[0])

title = soup.find(id="productTitle").get_text().strip()

BUY_PRICE = 3200

if price < BUY_PRICE:
    message = f"{title} is now {price}"

    with smtplib.SMTP("smtp.gmail.com", port=587) as connection:
        connection.starttls()
        result = connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs=MY_EMAIL,
            msg=f"Subject:Amazon Price Alert!\n\n{message}\n{url}".encode("utf-8")
        )
