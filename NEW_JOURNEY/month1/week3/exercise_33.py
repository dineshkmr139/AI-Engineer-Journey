from pydantic import BaseModel, ValidationError, Field
from typing import Literal

class Party(BaseModel):
    party_id: int = Field(gt=0)
    name: str = Field(min_length=3)
    status: Literal["ACTIVE","INACTIVE"]


party_data = {
    "party_id": 123,
    "name": "Dinesh",
    "status": "ACTIVE"
}
try:
        
    #party1 = Party.model_validate(party_data)
    party1 = Party.model_validate(party_data)
    print(party1)
    print(party1.name)
except ValidationError as error:
    print("Validation failed:")