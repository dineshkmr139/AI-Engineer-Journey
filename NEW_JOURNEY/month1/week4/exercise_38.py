from fastapi import FastAPI
from pydantic import BaseModel 


app = FastAPI()

class Customer(BaseModel):
    name:str
    mobile:str
    plan:str 

@app.post("/create-customer")
def create_customer(customer : Customer):
    return {
        "name":customer.name,
        "mobile":customer.mobile,
        "plan":customer.plan
    }
