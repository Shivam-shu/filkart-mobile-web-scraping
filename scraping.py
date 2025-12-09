import requests
from bs4 import BeautifulSoup
import pandas as pd
Product_name = []
Prices = []

Reviews = []
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}
url = "https://www.flipkart.com/search?q=mobile+5g&sid=tyy%2C4io&as=on&as-show=on&otracker=AS_QueryStore_HistoryAutoSuggest_1_5_na_na_na&otracker1=AS_QueryStore_HistoryAutoSuggest_1_5_na_na_na&as-pos=1&as-type=HISTORY&suggestionId=mobile+5g%7CMobiles&requestId=f0762694-0367-4149-9a64-cd4b883d017f&as-backfill=on"
r = requests.get(url)
soup = BeautifulSoup(r.text,"lxml")
box = soup.find_all("div", class_="jIjQ8S")
for item in box:
        name = item.find('div', class_='RG5Slk')
        Product_name.append(name.text if name else "N/A")

        # Price
        price = item.find('div', class_='hZ3P6w DeU9vF')
        Prices.append(price.text if price else "N/A")



        # Review
        review = item.find('div', class_='MKiFS6')
        Reviews.append(review.text if review else "N/A")
df = pd.DataFrame({
    "Product name": Product_name,
    "Prices": Prices,
    
    "Reviews": Reviews
})
df.to_csv('D:/flask/flipkart_mobiles.csv', index=False)