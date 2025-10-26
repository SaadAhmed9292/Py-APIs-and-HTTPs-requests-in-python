import requests

url = "https://httpbin.org/post"
data = {"course": "Python", "level": "Beginner"}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response JSON:")
print(response.json())
