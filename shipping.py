import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url)

print("სტატუს კოდი:", response.status_code)
print("მიღებული მონაცემი:", response.json())
print('ტატო შენ საუკეთესო  ხარ'