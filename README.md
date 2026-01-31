# python-web-scraper
A beginner-friendly Python web scraping project that collects quotes, authors, and tags from quotes.toscrape.com and saves the data into a CSV file.
# Python Web Scraper

This project is a simple Python web scraper that extracts quotes, authors, and tags from the website **quotes.toscrape.com** using the `Requests` and `BeautifulSoup` libraries.

It is designed as a beginner-friendly scraping project demonstrating how to collect structured data from a webpage and store it in a CSV file.



##  Tools & Libraries Used
- Python
- Requests
- BeautifulSoup (bs4)
- CSV



##  What the Scraper Collects
- Quote text  
- Author name  
- Tags for each quote  

The scraper loops through **all available pages** on the site until no more quotes are found.



##  Project Structure
python-web-scraper/
│── scrape_quotes.py # main web scraper script
│── scrape_quotes.ipynb # Colab notebook version of the scraper
│── quotes.csv # output file containing all scraped quotes
│── README.md # project documentation


##  How to Run the Script

Make sure you have `requests` and `bs4` installed:

```bash
pip install requests beautifulsoup4

python scrape_quotes.py

