# session - 23 :

# Task - 1 : <p>Create 'weather_project.ipynb' that calls the Open-Meteo forecast API ('https://api.open-meteo.com/v1/forecast') for Ahmedabad (23.03, 72.58), Surat (21.17, 72.83), Rajkot (22.30, 70.80), Bhuj (23.25, 69.67) and Vadodara (22.31, 73.18) with params daily='temperature_2m_max,temperature_2m_min,precipitation_sum', forecast_days=7 and timezone='Asia/Kolkata'. Save 35 rows to 'gujarat_forecast.csv' with city, date, temp_max_c, temp_min_c and rain_mm. Constraint: Use the csv module.</p>
import requests
import csv

url = "https://api.open-meteo.com/v1/forecast"

cities = {
    "Ahmedabad": (23.03, 72.58),
    "Surat": (21.17, 72.83),
    "Rajkot": (22.30, 70.80),
    "Bhuj": (23.25, 69.67),
    "Vadodara": (22.31, 73.18)
}

rows = []

for city, (lat, lon) in cities.items():

    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "forecast_days": 7,
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    daily = response.json()["daily"]

    for i in range(7):

        rows.append({
            "city": city,
            "date": daily["time"][i],
            "temp_max_c": daily["temperature_2m_max"][i],
            "temp_min_c": daily["temperature_2m_min"][i],
            "rain_mm": daily["precipitation_sum"][i]
        })


with open("gujarat_forecast.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "city", "date", "temp_max_c",
            "temp_min_c", "rain_mm"
        ]
    )

    writer.writeheader()
    writer.writerows(rows)

print("Total Rows:", len(rows))

# Task - 2 : In 'weather_project.ipynb', build a multi-API chain for 'Gandhinagar', 'Anand' and 'Mehsana': call the Open-Meteo geocoding API ('https://geocoding-api.open-meteo.com/v1/search' with name and count=1) for latitude and longitude, then the forecast API with those values. Pick each city's best outdoor fest day (lowest rain_mm among days with temp_max_c at or below 36, or null if none) and save the picks to 'outdoor_days.json'. Hint: The geocoding matches are inside the 'results' list.</p>
import requests
import json

geo_url = "https://geocoding-api.open-meteo.com/v1/search"

city_names = ["Gandhinagar", "Anand", "Mehsana"]

picks = []

for city in city_names:

    geo_response = requests.get(
        geo_url,
        params={"name": city, "count": 1, "countryCode": "IN"},
        timeout=10
    )

    geo_response.raise_for_status()

    results = geo_response.json().get("results", [])

    if not results:
        picks.append({"city": city, "best_day": None})
        continue

    location = results[0]

    lat = location["latitude"]
    lon = location["longitude"]

    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "forecast_days": 7,
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    daily = response.json()["daily"]

    possible_days = []

    for i in range(7):

        temp = daily["temperature_2m_max"][i]
        rain = daily["precipitation_sum"][i]

        if temp is not None and rain is not None and temp <= 36:

            possible_days.append({
                "date": daily["time"][i],
                "rain_mm": rain,
                "temp_max_c": temp
            })

    if possible_days:
        best = min(possible_days, key=lambda x: x["rain_mm"])
    else:
        best = None

    picks.append({
        "city": city,
        "best_day": best
    })


with open("outdoor_days.json", "w") as file:
    json.dump(picks, file, indent=2)

for pick in picks:
    print(pick)

# Task - 3 : Finish with 'weather_brief.py' that reads 'gujarat_forecast.csv' and prints the hottest city-day and the city with the most total rain. Add fetch_forecast(lat, lon) that uses timeout=10 and try/except requests.exceptions.RequestException so a failed call prints a message and returns None. Test it once with a valid call for Bhuj and once with an unreachable host, run the script with `python weather_brief.py`, and submit it.</p>
import csv
import requests

URL = "https://api.open-meteo.com/v1/forecast"


def fetch_forecast(lat, lon, url=URL):

    try:
        response = requests.get(
            url,
            params={
                "latitude": lat,
                "longitude": lon,
                "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
                "forecast_days": 7,
                "timezone": "Asia/Kolkata"
            },
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:
        print("Forecast request failed:", error)
        return None


with open("gujarat_forecast.csv", "r") as file:
    rows = list(csv.DictReader(file))


hottest = max(rows, key=lambda x: float(x["temp_max_c"]))

print("Hottest City:", hottest["city"])
print("Date:", hottest["date"])
print("Temperature:", hottest["temp_max_c"])


rain_totals = {}

for row in rows:

    city = row["city"]

    rain_totals[city] = rain_totals.get(city, 0) + float(row["rain_mm"])


rainiest = max(rain_totals, key=rain_totals.get)

print("Most Rain:", rainiest)
print("Total Rain:", rain_totals[rainiest])


print("Valid Call:", fetch_forecast(23.25, 69.67) is not None)

print("Invalid Call:", fetch_forecast(
    23.25,
    69.67,
    url="https://unreachable.invalid/v1/forecast"
))

# output : 
# Total Rows: 35
# {'city': 'Gandhinagar', 'best_day': {'date': '2026-12-24', 'rain_mm': 0.0, 'temp_max_c': 27.8}}
# {'city': 'Anand', 'best_day': {'date': '2026-12-24', 'rain_mm': 0.0, 'temp_max_c': 27.9}}
# {'city': 'Mehsana', 'best_day': {'date': '2026-12-24', 'rain_mm': 0.0, 'temp_max_c': 26.9}}
# Hottest City: Surat
# Date: 2026-12-30
# Temperature: 30.1
# Most Rain: Ahmedabad
# Total Rain: 0.0
# Valid Call: True
# Forecast request failed: HTTPSConnectionPool(host='unreachable.invalid', port=443): Max retries exceeded with url: /v1/forecast?latitude=23.25&longitude=69.67&daily=temperature_2m_max%2Ctemperature_2m_min%2Cprecipitation_sum&forecast_days=7&timezone=Asia%2FKolkata (Caused by NameResolutionError("HTTPSConnection(host='unreachable.invalid', port=443): Failed to resolve 'unreachable.invalid' ([Errno 11001] getaddrinfo failed)"))
# Invalid Call: None