import requests
from bs4 import BeautifulSoup

url = 'https://realpython.github.io/fake-jobs/'

response = requests.get(url, timeout=20)

soup = BeautifulSoup(response.text, 'html.parser')

for div in soup.find_all('div', class_='card-content'):
    print(div.find('h2').text)
    print(div.find('h3').text)
    print(div.find('p', class_='location').text)
    print('')