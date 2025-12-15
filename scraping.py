import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com"
response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')
quotes = soup.find_all('span', class_='text')

print("Quotes found on the page:\n")
for quote in quotes:
    print("*",quote.get_text())