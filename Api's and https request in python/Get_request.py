import requests

names = ["Saad", "Maqsood", "Hassan", "Aijaz"]

for name in names:
    url = f"https://api.agify.io?name={name}"
    response = requests.get(url)
    data = response.json()
    print(f"Predicted age for {name}: {data['age']}")


