import requests

# Example: Badin, Pakistan
latitude = 24.6550
longitude = 68.8370

url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    current = data.get("current", {})
    print("🌦 Current Weather in Badin:")
    print(f"Temperature: {current.get('temperature_2m')}°C")
    print(f"Humidity: {current.get('relative_humidity_2m')}%")
    print(f"Wind Speed: {current.get('wind_speed_10m')} km/h")
else:
    print(f"Error fetching data. Status code: {response.status_code}")
