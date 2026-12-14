import requests
from bs4 import BeautifulSoup

headlines = []

url = "https://www.bbc.com/news"
try:
    response = requests.get(url)
    print(response.status_code)
except requests.exceptions.RequestException as e:
    raise SystemExit(e)

soup = BeautifulSoup(response.text, "html.parser")
headline_tags = soup.select('h2[data-testid="card-headline"]')
for tag in headline_tags:
    title = tag.get_text(strip=True)
    if title and title not in headlines:
        headlines.append(title)

if headlines:
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for index, headline in enumerate(headlines, start=1):
            file.write(f"{index}. {headline}\n")
    print(f"Saved {len(headlines)} headlines to headlines.txt")
else:
    print("No headlines found!")
