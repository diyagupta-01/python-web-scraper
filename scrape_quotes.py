import requests
from bs4 import BeautifulSoup
import csv

url = "https://quotes.toscrape.com"
all_quotes = []
page = 1

while True:
    response = requests.get(f"{url}/page/{page}/")
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = soup.find_all("div", class_="quote")
    if not quotes:
        break

    for q in quotes:
        text = q.find("span", class_="text").get_text()
        author = q.find("small", class_="author").get_text()
        tags = [tag.get_text() for tag in q.find_all("a", class_="tag")]

        all_quotes.append({
            "text": text,
            "author": author,
            "tags": ", ".join(tags)
        })

    page += 1

with open("quotes.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["text", "author", "tags"])
    writer.writeheader()
    writer.writerows(all_quotes)

print("Scraping completed! Saved to quotes.csv")
