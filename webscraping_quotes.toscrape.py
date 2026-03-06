import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url, timeout=20)

soup = BeautifulSoup(response.text, "html.parser")

for div in soup.find_all('div', class_="quote"):
    print(div.find('span', class_='text').text)
    print(div.find('small', class_='author').text)
    print('')