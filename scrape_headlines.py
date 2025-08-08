import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Find all elements with class used for headlines
    headlines = soup.find_all("h2", class_="sc-gnVZpE gbSfGJ")  # You can also try just 'h2'

    with open("headlines.txt", "w", encoding="utf-8") as file:
        count = 1
        for headline in headlines:
            text = headline.get_text(strip=True)
            if text:
                file.write(f"{count}. {text}\n")
                count += 1

    print("✅ Headlines saved to 'headlines.txt'")
else:
    print("❌ Error:", response.status_code)
