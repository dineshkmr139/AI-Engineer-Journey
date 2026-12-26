import httpx

url = "https://jsonplaceholder.typicode.com/users/1"

response = httpx.get(url, timeout = 10.0)
response.raise_for_status()

data = response.json()
print(data)

print("User id : ", data["id"])
print("Name : ", data["name"])
print("Address Street : ", data["address"]["street"])