from dataclasses import dataclass

@dataclass
class Party:
    party_id:int
    name:str
    status:str

party1 = Party(1001, "Dinesh", "ACTIVE")
print(party1.status)