import os
from pydantic import BaseModel, ValidationError
import httpx

# Define expected API response structure
class User(BaseModel):
    id: int
    name: str
    email: str
    phone: str
# Read URL from environment variable
url = os.getenv("API_URL")

print(url)

try:
    response = httpx.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()

    # Validate response using Pydantic
    user = User.model_validate(data)
    print(user)

except ValidationError as error:
    print("Validation failed:")