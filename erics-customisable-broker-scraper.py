# scraper.py
import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://finance.yahoo.com/screener/predefined/ms_financial_services"
HEADERS = {"User-Agent": "Mozilla/5.0"}

response = requests.get(URL, headers=HEADERS)
soup = BeautifulSoup(response.text, 'html.parser')

table = soup.select("table tbody tr")
data = []

for row in table:
    cols = row.find_all("td")
    if len(cols) >= 7:
        symbol = cols[0].text.strip()
        name = cols[1].text.strip()
        price = cols[2].text.strip()
        change = cols[3].text.strip()
        percent_change = cols[4].text.strip()
        volume = cols[5].text.strip()
        market_cap = cols[6].text.strip()
        profile_url = f"https://finance.yahoo.com/quote/{symbol}"

        data.append([name, symbol, market_cap, price, profile_url])

df = pd.DataFrame(data, columns=["Name", "Symbol", "Market Cap", "Price", "Profile URL"])
df.to_csv("sample_output.csv", index=False)

print("Scraping complete. Data saved to sample_output.csv")
