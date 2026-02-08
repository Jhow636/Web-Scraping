import requests
import time
import csv
from bs4 import BeautifulSoup
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36'
}

all_books = []

n = 1
while n <= 5:
    try:
        url = f'https://www.estantevirtual.com.br/ensino-de-idiomas?idioma=ingles&page={n}'
        response = requests.get(url, headers=headers)
        time.sleep(1)

        soup = BeautifulSoup(response.content, 'html.parser')

        all_book_data = soup.find_all('div', class_='product-item product-list__item')


        for containers in all_book_data:
            title_element = containers.find('h2', class_='product-item__title product-item__title--mt product-item__name')
            price_element = containers.find('span', class_='product-item__sale-price product-item__text--darken')

            title = title_element.text.strip() if title_element else 'No title'
            price = price_element.text.replace('R$\xa0', '').strip() if price_element else '0,00'
            clean_price = price.replace(',', '.')
            float_price = float(clean_price)

            all_books.append({'title': title, 'price': float_price})
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar página nº{n}: {e}")

    n += 1

keys = all_books[0].keys()

with open('books.csv', 'w', newline='', encoding='utf-8') as output_file:
    dict_writer = csv.DictWriter(output_file, fieldnames=keys)
    dict_writer.writeheader()
    dict_writer.writerows(all_books)









