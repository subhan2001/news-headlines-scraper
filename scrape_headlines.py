import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
print("Status Code:", response.status_code)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")

    # ✅ Find all headlines inside h1, h2, h3 tags
    headline_tags = soup.find_all(['h1', 'h2', 'h3'])

    with open("headlines.txt", "w", encoding="utf-8") as file:
        count = 1
        for tag in headline_tags:
            text = tag.get_text(strip=True)
            if text and len(text.split()) > 3:  # Only take meaningful headlines
                file.write(f"{count}. {text}\n")
                count += 1

    print(f"✅ {count-1} headlines saved to 'headlines.txt'")
else:
    print("❌ Failed to load the page.")
