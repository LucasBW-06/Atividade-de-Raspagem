import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url, timeout=20)

soup = BeautifulSoup(response.text, "html.parser")

for li in soup.find_all('li', class_='col-xs-6 col-sm-4 col-md-3 col-lg-3'):
    print(f'{li.find('h3').find('a').attrs['title']}: {li.find('p', class_='price_color').text.replace('Â', '')}')