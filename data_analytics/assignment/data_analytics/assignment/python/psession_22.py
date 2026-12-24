# session - 22 :

# Task - 1 : Create 'api_advanced.ipynb' with a requests.Session() and set session.headers.update({'X-Student': <your name>}). Call 'https://httpbin.org/cookies/set?course=data_science', then 'https://httpbin.org/headers' and 'https://httpbin.org/cookies' with the same session. Print the headers and cookies the server reports, proving both persisted across calls. Hint: httpbin redirects after setting a cookie, and Session follows redirects and stores the cookie automatically.</p>

import requests

session = requests.Session()

session.headers.update({'X-Student': 'Noori'})

session.get(
    'https://httpbin.org/cookies/set?course=data_science'
)

r1 = session.get('https://httpbin.org/headers')
r2 = session.get('https://httpbin.org/cookies')

print("Headers:", r1.json()['headers'])
print("Cookies:", r2.json()['cookies'])

# Task - 2 : Build 'auth_report.json' from five httpbin calls: an API key sent in the header X-API-Key to /headers, the same key as query parameter api_key to /get, a Bearer token (headers={'Authorization': 'Bearer test_token_123'}) to /bearer, basic auth with auth=('student', 'pass123') to /basic-auth/student/pass123, and /bearer without the header (it returns 401). Record call name, status and a one-line result for each.</p>

import requests
import json

base = "https://httpbin.org"

report = []

r = requests.get(
    base + "/headers",
    headers={"X-API-Key": "demo_key_123"}
)

report.append({
    "call": "API Key Header",
    "status": r.status_code,
    "result": "Header authentication tested"
})

r = requests.get(
    base + "/get",
    params={"api_key": "demo_key_123"}
)

report.append({
    "call": "API Key Query",
    "status": r.status_code,
    "result": "Query authentication tested"
})

r = requests.get(
    base + "/bearer",
    headers={"Authorization": "Bearer test_token_123"}
)

report.append({
    "call": "Bearer Token",
    "status": r.status_code,
    "result": "Bearer authentication tested"
})

r = requests.get(
    base + "/basic-auth/student/pass123",
    auth=("student", "pass123")
)

report.append({
    "call": "Basic Auth",
    "status": r.status_code,
    "result": "Basic authentication tested"
})

r = requests.get(base + "/bearer")

report.append({
    "call": "No Bearer Token",
    "status": r.status_code,
    "result": "Unauthorized" if r.status_code == 401 else "Unexpected status"
})

with open("auth_report.json", "w") as file:
    json.dump(report, file, indent=2)

for item in report:
    print(item)

# Task - 3 : Compare sequential and concurrent calls with asyncio: define async def fake_api_call(i) that awaits asyncio.sleep(1) and returns i, run 5 calls one after another, then again with asyncio.gather(), and print both timings from time.perf_counter() (about 5 s and about 1 s). Hint: In Jupyter use await main() directly, because asyncio.run() fails when a loop is already running. Constraint: Do not install aiohttp or any other package.</p>

import asyncio
import time

async def fake_api_call(i):
    await asyncio.sleep(1)
    return i


async def main():

    start = time.perf_counter()

    for i in range(5):
        await fake_api_call(i)

    print("Sequential:", round(time.perf_counter() - start, 2))


    start = time.perf_counter()

    await asyncio.gather(
        *(fake_api_call(i) for i in range(5))
    )

    print("Concurrent:", round(time.perf_counter() - start, 2))


asyncio.run(main())

# Task - 4 : Finish with a simulated OAuth flow in 'fake_oauth.py': token_endpoint(client_id, client_secret) returns {'access_token': 'tok_' plus str(time.time()), 'token_type': 'Bearer', 'expires_in': 3} for 'demo_app' and 'demo_secret', else raises PermissionError. Write get_profile() that refreshes the token automatically once time.time() passes expiry. Call it, wait 4 seconds, call again, and write each token request to 'oauth_flow.log' (exactly 2 lines). Constraint: Keep it local; do not register with any real OAuth provider.</p>

import time

_token = None
_expiry = 0

def token_endpoint(client_id, client_secret):

    if client_id != "demo_app" or client_secret != "demo_secret":
        raise PermissionError("Invalid credentials")

    with open("oauth_flow.log", "a") as file:
        file.write("Token requested\n")

    return {
        "access_token": "tok_" + str(time.time()),
        "token_type": "Bearer",
        "expires_in": 3
    }


def get_profile():

    global _token, _expiry

    if _token is None or time.time() >= _expiry:

        _token = token_endpoint("demo_app", "demo_secret")
        _expiry = time.time() + _token["expires_in"]

    return {
        "user": "demo_student",
        "access_token": _token["access_token"]
    }


# Clear previous log
with open("oauth_flow.log", "w") as file:
    pass

print("First:", get_profile())

time.sleep(4)

print("Second:", get_profile())

with open("oauth_flow.log", "r") as file:
    print("Token Requests:", len(file.readlines()))

# output 

# headers: {'Accept': '*/*', 'Accept-Encoding': 'gzip, deflate, zstd', 'Cookie': 'course=data_science', 'Host': 'httpbin.org', 'User-Agent': 'python-requests/2.34.2', 'X-Student': 'Noori'}
# Cookies: {'course': 'data_science'}
# {'call': 'API Key Header', 'status': 200, 'result': 'Header authentication tested'}
# {'call': 'API Key Query', 'status': 200, 'result': 'Query authentication tested'}
# {'call': 'Bearer Token', 'status': 200, 'result': 'Bearer authentication tested'}
# {'call': 'Basic Auth', 'status': 200, 'result': 'Basic authentication tested'}
# {'call': 'No Bearer Token', 'status': 401, 'result': 'Unauthorized'}
# Sequential: 5.03
# Concurrent: 1.01
# First: {'user': 'demo_student', 'access_token': 'tok_1798119717.8509274'}
# Second: {'user': 'demo_student', 'access_token': 'tok_1798119721.85244'}
# Token Requests: 2