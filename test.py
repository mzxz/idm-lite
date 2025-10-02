import requests

URL = "https://jsonplaceholder.typicode.com/todos/1"   # reliable fake API
# URL = "https://httpbingo.org/get"                     # httpbin alternative

r = requests.get(URL, timeout=10)
r.raise_for_status()
print("Status:", r.status_code)
print("JSON:", r.json())
