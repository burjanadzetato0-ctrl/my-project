import requests
url = "https://api.open-meteo.com/v1/forecast?latitude=41.7151&longitude=44.8268&current=temperature_2m"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print('ამინდი: ', data['current']['temperature_2m'])