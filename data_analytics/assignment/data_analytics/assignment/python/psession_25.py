# Session - 25 : 

# Task - 1 : Create 'aqi_insights.ipynb' that loads 'aqi_hourly_raw.json' and 'aqi_tracker.csv' from the last session. Find the most volatile city using statistics.pstdev() of its non-None hourly values, list the cities whose avg_pm25 is below the mean of all cities' averages, and count the hourly readings above 60 across all cities. Save the answers to 'aqi_insights.json'. Hint: If you missed the last session, fetch 24 PM2.5 values for any 5 cities and save them in the same shapes.</p>
import json
import csv
import statistics

with open("aqi_hourly_raw.json", "r") as file:
    hourly_data = json.load(file)

with open("aqi_tracker.csv", "r") as file:
    city_rows = list(csv.DictReader(file))


volatility = {}

for city, values in hourly_data.items():

    valid = [v for v in values if v is not None]

    if valid:
        volatility[city] = statistics.pstdev(valid)


most_volatile = max(volatility, key=volatility.get)


averages = [
    float(row["avg_pm25"])
    for row in city_rows
    if row["avg_pm25"]
]

mean_average = statistics.mean(averages)


below_mean = [
    row["city"]
    for row in city_rows
    if row["avg_pm25"]
    and float(row["avg_pm25"]) < mean_average
]


above_60 = sum(
    1
    for values in hourly_data.values()
    for value in values
    if value is not None and value > 60
)


insights = {
    "most_volatile_city": most_volatile,
    "mean_city_average": round(mean_average, 2),
    "cities_below_mean": below_mean,
    "readings_above_60": above_60
}


with open("aqi_insights.json", "w") as file:
    json.dump(insights, file, indent=2)

print(insights)

# Task - 2 : Rank the cities 1 to 10 by avg_pm25 from highest to lowest and label each with your own simple band: up to 30 'Good', up to 60 'Satisfactory', up to 90 'Moderate', up to 120 'Poor', above 120 'Very poor'. Save 'aqi_ranking.csv' with rank, city, avg_pm25 and band, and print the top 3 cities.</p>
import csv

def band(avg):

    if avg <= 30:
        return "Good"

    elif avg <= 60:
        return "Satisfactory"

    elif avg <= 90:
        return "Moderate"

    elif avg <= 120:
        return "Poor"

    else:
        return "Very poor"


ranked = sorted(
    city_rows,
    key=lambda x: float(x["avg_pm25"]) if x["avg_pm25"] else float("-inf"),
    reverse=True
)

ranking = []

for rank, row in enumerate(ranked, start=1):

    avg = float(row["avg_pm25"]) if row["avg_pm25"] else None

    ranking.append({
        "rank": rank,
        "city": row["city"],
        "avg_pm25": avg,
        "band": band(avg) if avg is not None else "No data"
    })


with open("aqi_ranking.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["rank", "city", "avg_pm25", "band"]
    )

    writer.writeheader()
    writer.writerows(ranking)


print("Top 3 Cities:")

for row in ranking[:3]:
    print(row)

# Task - 3 : Write 'aqi_hourly_job.py' with run_once() that fetches the 10 cities and appends one row per city (timestamp, city, pm2_5 for the current hour) to 'aqi_history.csv', writing the header only once. Add a loop using INTERVAL_SECONDS = 3600, but test with INTERVAL_SECONDS = 20 and ROUNDS = 3. After the test run the file must hold 30 data rows. Hint: Use datetime.now().hour as the index into the 24 hourly values.</p>
def run_once():
    pass

# Task - 4 : Finish by adding fetch_city(lat, lon, retries=3) to 'aqi_hourly_job.py' using timeout=10, waiting 2 ** attempt seconds before a retry on HTTP 429 or a RequestException, and writing each failure with a timestamp to 'aqi_errors.log'. Test once with hourly='not_a_variable' (the API replies 400) and once with an unreachable host; the log must have at least 2 lines. Submit the script and log.</p>
def fetch_city(lat, lon, retries=3):
    pass