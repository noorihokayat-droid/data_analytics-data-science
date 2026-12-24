import csv
import time
from datetime import datetime
from pathlib import Path
import requests

URL = 'https://air-quality-api.open-meteo.com/v1/air-quality'
CITIES = {
    'Ahmedabad': (23.03, 72.58), 'Surat': (21.17, 72.83),
    'Vadodara': (22.31, 73.18), 'Rajkot': (22.30, 70.80),
    'Mumbai': (19.08, 72.88), 'Delhi': (28.61, 77.21),
    'Pune': (18.52, 73.86), 'Bengaluru': (12.97, 77.59),
    'Chennai': (13.08, 80.27), 'Kolkata': (22.57, 88.36)
}
INTERVAL_SECONDS = 3600  # Production interval
ROUNDS = 3


def log_failure(message):
    with open('aqi_errors.log', 'a', encoding='utf-8') as file:
        file.write(f'{datetime.now().isoformat(timespec="seconds")} | {message}\n')


def fetch_city(lat, lon, retries=3, hourly='pm2_5', url=URL):
    for attempt in range(retries):
        try:
            response = requests.get(url, params={
                'latitude': lat, 'longitude': lon,
                'hourly': hourly, 'forecast_days': 1,
                'timezone': 'Asia/Kolkata'
            }, timeout=10)
            if response.status_code == 429:
                log_failure(f'HTTP 429 attempt {attempt + 1}: {response.url}')
                if attempt < retries - 1:
                    time.sleep(2 ** attempt)
                    continue
                return None
            if response.status_code >= 400:
                log_failure(f'HTTP {response.status_code}: {response.url}')
                return None  # Other 4xx errors should not be retried
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as error:
            log_failure(f'Attempt {attempt + 1}: {error}')
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
    return None


def run_once():
    file_path = Path('aqi_history.csv')
    write_header = not file_path.exists() or file_path.stat().st_size == 0
    hour = datetime.now().hour
    timestamp = datetime.now().isoformat(timespec='seconds')
    with open(file_path, 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if write_header:
            writer.writerow(['timestamp', 'city', 'pm2_5'])
        for city, (lat, lon) in CITIES.items():
            result = fetch_city(lat, lon)
            values = result.get('hourly', {}).get('pm2_5', []) if result else []
            value = values[hour] if len(values) > hour else None
            writer.writerow([timestamp, city, value])
    print('Appended 10 city rows:', timestamp)


if __name__ == '__main__':
    # Test failure handling and produce at least two log lines.
    fetch_city(22.30, 70.80, hourly='not_a_variable')
    fetch_city(22.30, 70.80, retries=2, url='https://unreachable.invalid/v1/air-quality')

    INTERVAL_SECONDS = 20  # Test setting; change back to 3600 for normal use
    ROUNDS = 3
    for round_number in range(ROUNDS):
        run_once()
        if round_number < ROUNDS - 1:
            time.sleep(INTERVAL_SECONDS)
