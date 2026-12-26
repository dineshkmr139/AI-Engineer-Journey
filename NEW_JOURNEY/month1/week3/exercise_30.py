class Party:

    def __init__(self, party_id, name, status):
        self.party_id = party_id
        self.name = name
        self.status = status

    def display_details(self):
        print(f"Party ID: {self.party_id}")
        print(f"Name: {self.name}")
        print(f"Status: {self.status}")


#create object 
party = Party(101, "dinesh", "Active")
print(party.party_id)
print(party.name)
print(party.status)

party.display_details()