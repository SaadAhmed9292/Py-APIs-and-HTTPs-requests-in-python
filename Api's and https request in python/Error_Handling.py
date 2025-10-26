import requests

url = "https://invalid-api-url.example.com"

try:
    response = requests.get(url)
    if response.status_code != 200:
        print(f"Error: Received status code {response.status_code}")
    else:
        print("Successful response!")
except requests.exceptions.RequestException as e:
    print("Network Error:", e)
