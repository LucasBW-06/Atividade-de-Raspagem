import requests
from bs4 import BeautifulSoup

url = 'https://github.com/trending'

response = requests.get(url, timeout=20)

soup = BeautifulSoup(response.text, 'html.parser')

for article in soup.find_all('article', class_='Box-row'):
    href = article.find('a', class_='Link').attrs['href'].split('/')
    print(f'{href[1]}: {href[2]}')
    language = article.find('span', class_='tmp-mr-3 d-inline-block ml-0')
    if language:
        print(language.text.replace('\n', ''))
    print('')