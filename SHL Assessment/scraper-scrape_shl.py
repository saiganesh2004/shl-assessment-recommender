import requests
import pandas as pd
from bs4 import BeautifulSoup

URL = "https://www.shl.com/solutions/products/product-catalog/"

def scrape():
    res = requests.get(URL)
    soup = BeautifulSoup(res.text, "html.parser")

    data = []
    cards = soup.select(".product-card")

    for c in cards:
        name = c.select_one("h3")
        desc = c.select_one(".product-description")
        link = c.select_one("a")

        if name and desc and link:
            data.append({
                "name": name.text.strip(),
                "description": desc.text.strip(),
                "url": link["href"],
                "test_type": "Knowledge & Skills"
            })

    df = pd.DataFrame(data)
    df.to_csv("datashl_catalog.csv", index=False)

if __name__ == "__main__":
    scrape()
