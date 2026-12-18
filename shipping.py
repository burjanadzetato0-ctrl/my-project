import requests

url = "https://jsonplaceholder.typicode.com/posts/5"
payload = {
    "title": "foo",
    "body": "bar",
    "userId": 1
}

response = requests.put(url, json=payload)

print("Status Code:", response.status_code)
print("Response JSON:", response.json())
print("Status Code:", response.status_code)
print("Response JSON:", response.json())