import httpx

# $env:API_URL = "https://jsonplaceholder.typicode.com/users/1"

import os
import httpx

# Read API URL from environment variable

url = os.getenv("API_URL")
print(url)

response = httpx.get(url, timeout=10)
response.raise_for_status()

print(response)
data = response.json()
print("data is here : \n",data)

