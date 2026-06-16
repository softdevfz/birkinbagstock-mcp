import requests

params = {
    "size": 30,
    "color": "Black",
    "max_price": 30000,
    "sort": "best",
    "limit": 5,
}

response = requests.get("https://birkinbagstock.com/api/v1/inventory", params=params, timeout=20)
response.raise_for_status()

for bag in response.json()["results"]:
    print(bag["title"], bag["price"], bag["merchant"], bag["detail_url"], bag["buy_url"])

