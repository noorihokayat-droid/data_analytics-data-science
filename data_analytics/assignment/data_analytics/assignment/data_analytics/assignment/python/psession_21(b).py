# session - 21(a part)

# Task - 1 :  Create 'posts_requests.ipynb' and send {'student': <your name>, 'course': 'data_science'} to 'https://httpbin.org/post' twice, once with data= and once with json=. For each, print the 'form' value, the 'json' value and the Content-Type header the server received (response.json()['headers']['Content-Type']). Save both parsed results in 'post_compare.json'.</p>
import requests
import json

url = "https://httpbin.org/post"

payload = {
    "student": "Noori",
    "course": "data_science"
}

r1 = requests.post(url, data=payload)
r2 = requests.post(url, json=payload)

form_result = r1.json()
json_result = r2.json()

print("Using data=")
print("Form:", form_result["form"])
print("JSON:", form_result["json"])
print("Content-Type:", form_result["headers"]["Content-Type"])

print("\nUsing json=")
print("Form:", json_result["form"])
print("JSON:", json_result["json"])
print("Content-Type:", json_result["headers"]["Content-Type"])

with open("post_compare.json", "w") as file:
    json.dump({
        "data": form_result,
        "json": json_result
    }, file, indent=2)

# Task - 2 : <p>Fetch 'https://jsonplaceholder.typicode.com/users' in 'posts_requests.ipynb' and parse the nested JSON into 10 flat dictionaries with id, name, username, email, city (address.city), lat (address.geo.lat as float) and company (company.name). Print the three users with the largest lat, using sorted() with a lambda key.</p>
import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/users"
)

users = response.json()

flat_users = []

for user in users:

    flat_users.append({
        "id": user["id"],
        "name": user["name"],
        "username": user["username"],
        "email": user["email"],
        "city": user["address"]["city"],
        "lat": float(user["address"]["geo"]["lat"]),
        "company": user["company"]["name"]
    })


top_3 = sorted(
    flat_users,
    key=lambda x: x["lat"],
    reverse=True
)[:3]

print("Top 3 Users by Latitude:")

for user in top_3:
    print(user["name"], user["lat"])

# Task - 3 : Save the 10 flat user dictionaries to 'jsonph_users.csv' using csv.DictWriter, then read the file back and print its row count (10) and column count (7). Hint: Call writeheader() before writerows(), and open the file with newline='' to avoid blank lines on Windows.</p>
import csv

fields = [
    "id", "name", "username", "email",
    "city", "lat", "company"
]

with open("jsonph_users.csv", "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(flat_users)


with open("jsonph_users.csv", "r") as file:

    reader = csv.DictReader(file)

    rows = list(reader)

    print("Row Count:", len(rows))
    print("Column Count:", len(reader.fieldnames))

# Task - 4 : Finish by fetching 'https://jsonplaceholder.typicode.com/posts', counting posts per userId (10 each), merging counts into the user rows, and saving 'user_post_counts.csv' and 'user_post_counts.json' with id, name, city and post_count. Print a check that post_count sums to 100. Run Restart & Run All and submit the notebook and both files.</p>
import requests
import csv
import json

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts"
)

posts = response.json()

counts = {}

for post in posts:

    uid = post["userId"]

    counts[uid] = counts.get(uid, 0) + 1


summary = []

for user in flat_users:

    summary.append({
        "id": user["id"],
        "name": user["name"],
        "city": user["city"],
        "post_count": counts.get(user["id"], 0)
    })


with open("user_post_counts.csv", "w", newline="") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["id", "name", "city", "post_count"]
    )

    writer.writeheader()
    writer.writerows(summary)


with open("user_post_counts.json", "w") as file:

    json.dump(summary, file, indent=2)


total_posts = sum(row["post_count"] for row in summary)

print("Total Posts:", total_posts)

# Output : 
# Using data=
# Form: {'course': 'data_science', 'student': 'Noori'}
# JSON: None
# Content-Type: application/x-www-form-urlencoded

# Using json=
# Form: {}
# JSON: {'course': 'data_science', 'student': 'Noori'}
# Content-Type: application/json
# Top 3 Users by Latitude:
# Patricia Lebsack 29.4572
# Kurtis Weissnat 24.8918
# Glenna Reichert 24.6463
# Row Count: 10
# Column Count: 7
# Total Posts: 100