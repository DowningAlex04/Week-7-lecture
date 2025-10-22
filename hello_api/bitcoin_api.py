import requests
from pprint import pprint

coindesk_url = 'https://claraj.github.io/mock-bitcoin/currentprice.json'

response = requests.get(coindesk_url)
data = response.json()
#pprint(data)

dollars_exchange_rate = data['bpi']['USD']['rate_float']
print(dollars_exchange_rate)

bitcoin = float(input('Enter the number of bitcoin: '))

bitcoin_value_USD = bitcoin * dollars_exchange_rate

print(f'${bitcoin} Bitcoin is equal to ${bitcoin_value_USD}')
