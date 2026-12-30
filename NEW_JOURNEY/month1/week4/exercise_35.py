import os
from pydantic import BaseModel, ValidationError
import httpx
import json

# Define expected API response structure
class User(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    address: dict
# Read URL from environment variable
url = os.getenv("API_URL")
print(url)
try:
    response = httpx.get(url, timeout=10)
    response.raise_for_status()
    print(" response type : \n",type(response))
    data = response.json()
    print(" data type : \n",type(data))
    print(data)
    # Validate response using Pydantic
    user = User.model_validate(data)
    print(user)


except ValidationError as error:
    print(error)