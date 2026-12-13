import requests

response = requests.get('https://api.github.com/repos/python/cpython')
print(response.status_code)
data = response.json()
print(data['full_name'])
print(data['stargazers_count'])
print(data['open_issues_count'])
print(data['description'])