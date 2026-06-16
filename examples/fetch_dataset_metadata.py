import requests

url = "https://birkinbagstock.com/data/dataset-metadata.json"
metadata = requests.get(url, timeout=20).json()

print(metadata["name"])
print(metadata["citation"])
for dist in metadata["distribution"]:
    print("-", dist["name"], dist["contentUrl"])

