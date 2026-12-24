# Session - 24 : 

# Task - 1 : Create 'aqi_tracker.ipynb' for a fictional 'CityAir Tracker' and fetch today's hourly PM2.5 for 10 cities from the Open-Meteo air quality API ('https://air-quality-api.open-meteo.com/v1/air-quality') with hourly='pm2_5', forecast_days=1 and timezone='Asia/Kolkata'. Cities: Ahmedabad 23.03 72.58, Surat 21.17 72.83, Vadodara 22.31 73.18, Rajkot 22.30 70.80, Mumbai 19.08 72.88, Delhi 28.61 77.21, Pune 18.52 73.86, Bengaluru 12.97 77.59, Chennai 13.08 80.27, Kolkata 22.57 88.36. Store 24 values per city in a dictionary. Hint: Some hours can come back as None; keep them as None.</p>
import requests

cities = {
    "Ahmedabad": (23.03, 72.58),
    "Surat": (21.17, 72.83),
    "Vadodara": (22.31, 73.18),
    "Rajkot": (22.30, 70.80),
    "Mumbai": (19.08, 72.88),
    "Delhi": (28.61, 77.21),
    "Pune": (18.52, 73.86),
    "Bengaluru": (12.97, 77.59),
    "Chennai": (13.08, 80.27),
    "Kolkata": (22.57, 88.36)
}

url = "https://air-quality-api.open-meteo.com/v1/air-quality"

hourly_data = {}

for city, (lat, lon) in cities.items():

    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "pm2_5",
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    values = response.json()["hourly"]["pm2_5"]

    hourly_data[city] = values

    print(city, ":", len(values), "values")

# Task - 2 : For each city in 'aqi_tracker.ipynb', compute first_pm25 (hour 0), last_pm25 (hour 23), change_pct = (last - first) / first * 100 rounded to 2 decimals (None if first is 0 or missing), high_pm25, low_pm25 and avg_pm25 rounded to 2 (ignoring None). Save the 10 rows to 'aqi_tracker.csv' with city plus those six columns (7 columns).</p>
import csv

summary = []

for city, values in hourly_data.items():

    first = values[0]
    last = values[23]

    valid = [v for v in values if v is not None]

    if first is not None and first != 0 and last is not None:
        change = round((last - first) / first * 100, 2)
    else:
        change = None

    high = max(valid) if valid else None
    low = min(valid) if valid else None
    avg = round(sum(valid) / len(valid), 2) if valid else None

    summary.append({
        "city": city,
        "first_pm25": first,
        "last_pm25": last,
        "change_pct": change,
        "high_pm25": high,
        "low_pm25": low,
        "avg_pm25": avg
    })


fields = [
    "city", "first_pm25", "last_pm25",
    "change_pct", "high_pm25",
    "low_pm25", "avg_pm25"
]

with open("aqi_tracker.csv", "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(summary)

print("Saved Rows:", len(summary))

# Task - 3 : Finish by saving the raw hourly readings as 'aqi_hourly_raw.json' (10 cities, 24 values each). Read both files back and print checks that the CSV has 10 rows and 7 columns and every city in the JSON has 24 values. Print a table of cities sorted by avg_pm25 from highest to lowest. Run Restart & Run All and submit the notebook and both files.</p>
import json
import csv

with open("aqi_hourly_raw.json", "w") as file:
    json.dump(hourly_data, file, indent=2)


with open("aqi_tracker.csv", "r") as file:

    reader = csv.DictReader(file)

    saved_rows = list(reader)

    columns = reader.fieldnames


with open("aqi_hourly_raw.json", "r") as file:
    saved_hourly = json.load(file)


print("CSV Rows:", len(saved_rows))
print("CSV Columns:", len(columns))

print(
    "Every City Has 24 Values:",
    all(len(v) == 24 for v in saved_hourly.values())
)


sorted_rows = sorted(
    saved_rows,
    key=lambda x: float(x["avg_pm25"]) if x["avg_pm25"] else float("-inf"),
    reverse=True
)

print("City | Average PM2.5")

for row in sorted_rows:
    print(row["city"], "|", row["avg_pm25"] or "No data")