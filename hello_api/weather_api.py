from pprint import pprint
import requests

url = 'https://api.openweathermap.org/data/2.5/weather?lat=44.98&lon=-93.2638&imperial&appid=fa830a74f794b8ab0a74f01fb090084a'

data = requests.get(url).json()
pprint(data)


temp = data['main']['temp']
print(f'the current temp is {temp}f')
