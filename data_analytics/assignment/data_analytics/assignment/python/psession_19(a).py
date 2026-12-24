# session - 19(a) :

# task - 1 : <p>Create 'api_intro.ipynb' and call 'https://jsonplaceholder.typicode.com/users/3' with urllib.request.urlopen, decode the bytes and parse them with json.loads(). Print the top-level keys, then the name, email, address city and company name (these are nested keys). Constraint: Do not use the requests library; it is taught in the next session.</p>
import json
from urllib.request import urlopen

url = "https://jsonplaceholder.typicode.com/users/3"

with urlopen(url) as response:
    data = response.read()

text = data.decode("utf-8")

user = json.loads(text)

print("Keys:", list(user.keys()))

print("Name:", user["name"])
print("Email:", user["email"])
print("City:", user["address"]["city"])
print("Company:", user["company"]["name"])

# Task - 2 :Design a REST plan for a fictional used two-wheeler marketplace at 'https://api.bikes-example.in/v1'. It does not exist, so never call it. Build a list of five call dictionaries: list bikes (GET /bikes?city=Surat&max_price=60000), get one bike (GET), add a listing (POST with a JSON body), change a price (PUT) and delete a listing (DELETE). Use urllib.parse.urlencode for query strings, add Content-Type and 'Authorization: Bearer <token>' headers, print 'METHOD URL' for each, and save the plan as 'bike_api_plan.json'.</p>
import json
from urllib.parse import urlencode

base = "https://api.bikes-example.in/v1"

headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer <token>"
}

plan = [
    {
        "method": "GET",
        "url": base + "/bikes?" + urlencode({
            "city": "Surat",
            "max_price": 60000
        }),
        "headers": headers,
        "body": None
    },
    {
        "method": "GET",
        "url": base + "/bikes/101",
        "headers": headers,
        "body": None
    },
    {
        "method": "POST",
        "url": base + "/bikes",
        "headers": headers,
        "body": {
            "brand": "Honda",
            "model": "Activa",
            "price": 45000
        }
    },
    {
        "method": "PUT",
        "url": base + "/bikes/101",
        "headers": headers,
        "body": {
            "price": 42000
        }
    },
    {
        "method": "DELETE",
        "url": base + "/bikes/101",
        "headers": headers,
        "body": None
    }
]

for call in plan:
    print(call["method"], call["url"])

with open("bike_api_plan.json", "w") as file:
    json.dump(plan, file, indent=2)

# Task - 3 : Make four live calls to JSONPlaceholder ('/posts?userId=2', '/posts/1', '/todos/5' and '/posts/9999') with urlopen, pausing time.sleep(1) between calls to respect rate limits. Record each URL, status, Content-Type header and item count (1 for a single object) in 'api_call_log.json'. The last call returns 404; record its code. Hint: urlopen raises urllib.error.HTTPError for a 404, so wrap the call in try/except.</p>
import json
import time

from urllib.request import urlopen
from urllib.error import HTTPError

base = "https://jsonplaceholder.typicode.com"

paths = [
    "/posts?userId=2",
    "/posts/1",
    "/todos/5",
    "/posts/9999"
]

log = []

for i, path in enumerate(paths):

    if i > 0:
        time.sleep(1)

    url = base + path

    try:
        with urlopen(url) as response:

            data = json.loads(response.read().decode("utf-8"))

            if isinstance(data, list):
                count = len(data)
            else:
                count = 1

            item = {
                "url": url,
                "status": response.status,
                "content_type": response.headers.get("Content-Type"),
                "item_count": count
            }

    except HTTPError as error:

        item = {
            "url": url,
            "status": error.code,
            "content_type": error.headers.get("Content-Type"),
            "item_count": 0
        }

    log.append(item)
    print(item)


with open("api_call_log.json", "w") as file:
    json.dump(log, file, indent=2)

# output : 
# Keys: ['id', 'name', 'username', 'email', 'address', 'phone', 'website', 'company']
# Name: Clementine Bauch
# Email: Nathan@yesenia.net
# City: McKenziehaven
# Company: Romaguera-Jacobson
# GET https://api.bikes-example.in/v1/bikes?city=Surat&max_price=60000
# GET https://api.bikes-example.in/v1/bikes/101
# POST https://api.bikes-example.in/v1/bikes
# PUT https://api.bikes-example.in/v1/bikes/101
# DELETE https://api.bikes-example.in/v1/bikes/101
# {'url': 'https://jsonplaceholder.typicode.com/posts?userId=2', 'status': 200, 'content_type': 'application/json; charset=utf-8', 'item_count': 10}
# {'url': 'https://jsonplaceholder.typicode.com/posts/1', 'status': 200, 'content_type': 'application/json; charset=utf-8', 'item_count': 1}
# {'url': 'https://jsonplaceholder.typicode.com/todos/5', 'status': 200, 'content_type': 'application/json; charset=utf-8', 'item_count': 1}
# {'url': 'https://jsonplaceholder.typicode.com/posts/9999', 'status': 404, 'content_type': 'application/json; charset=utf-8', 'item_count': 0}