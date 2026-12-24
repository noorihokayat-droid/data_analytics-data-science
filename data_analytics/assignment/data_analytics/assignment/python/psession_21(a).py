# session - 21(a) :

# Task - 1 : <p>Create 'todo_requests.ipynb' and call requests.get('https://jsonplaceholder.typicode.com/todos'). Print the status_code (200), the type and length of .json() (a list of 200), and the titles of the first three todos. If the status is not 200, print the response text instead.</p>
import requests

url = "https://jsonplaceholder.typicode.com/todos"

response = requests.get(url)

print("Status Code:", response.status_code)

if response.status_code == 200:

    todos = response.json()

    print("Type:", type(todos))
    print("Total Todos:", len(todos))

    for todo in todos[:3]:
        print(todo['title'])

else:
    print(response.text)

# Task - 2 : Use the params argument to fetch todos for each userId from 1 to 10 in a loop with params={'userId': uid}, and count how many are completed. Print a table of userId, total (20 each), completed and completion percent rounded to 1 decimal, and print response.url once to show the query string. Hint: JSON true becomes Python True, so test todo['completed'] directly.</p>
import requests

url = "https://jsonplaceholder.typicode.com/todos"

print("UserID | Total | Completed | Percentage")

for uid in range(1, 11):

    response = requests.get(
        url,
        params={'userId': uid}
    )

    if response.status_code == 200:

        todos = response.json()

        total = len(todos)

        completed = sum(todo['completed'] for todo in todos)

        percentage = round((completed / total) * 100, 1)

        print(uid, "|", total, "|", completed, "|", percentage)

        if uid == 1:
            print("URL:", response.url)

# Task - 3 : Send three requests.post() calls to 'https://jsonplaceholder.typicode.com/todos' with data={'userId': 11, 'title': <your own todo>, 'completed': 'false'}. Print each status_code (201) and the id from .json() (201). Then GET '/todos/201' and print its status_code, which is 404 because the API fakes saving.</p>
import requests

url = "https://jsonplaceholder.typicode.com/todos"

titles = [
    "Complete Python Assignment",
    "Practice SQL",
    "Study Data Analytics"
]

for title in titles:

    data = {
        'userId': 11,
        'title': title,
        'completed': 'false'
    }

    response = requests.post(url, data=data)

    print("Status:", response.status_code)
    print("ID:", response.json().get('id'))


response = requests.get(url + "/201")

print("GET Status:", response.status_code)

# task - 4 : Finish with a script 'jsonph_client.py' containing get_json(path, params=None) that calls the API with timeout=10, returns .json() for status 200, and otherwise raises RuntimeError with the status code in the message. Test '/todos/1' (works) and '/todos/9999' (error caught and printed) and run it with `python jsonph_client.py`. Submit the script.</p>
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_json(path, params=None):

    response = requests.get(
        BASE_URL + path,
        params=params,
        timeout=10
    )

    if response.status_code == 200:
        return response.json()

    else:
        raise RuntimeError(
            f"HTTP status {response.status_code}"
        )


try:

    print("Todo 1:", get_json("/todos/1"))

    print("Todo 9999:", get_json("/todos/9999"))

except RuntimeError as error:

    print("Caught Error:", error)