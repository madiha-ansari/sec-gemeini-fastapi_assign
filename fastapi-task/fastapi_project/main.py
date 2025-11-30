from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# 1. FastAPI instance
app = FastAPI()

# 3. In-memory dictionary as a fake database
users = {
    "Ali": {"pin": 1234, "bank_balance": 10000},
    "Ahmed": {"pin": 4321, "bank_balance": 5000}
}

# Models for request bodies
class Auth(BaseModel):
    name: str
    pin_number: int

class Transfer(BaseModel):
    sender: str
    recipient: str
    amount: float

# 2. Sample endpoints
@app.get("/")
def read_root():
    # Returns a simple message
    return {"message": "Welcome to the FastAPI Bank!"}

@app.post("/authenticate")
def authenticate(auth: Auth):
    # Authenticates a user
    if auth.name in users and users[auth.name]["pin"] == auth.pin_number:
        return {"message": "Authentication successful"}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/bank-transfer")
def bank_transfer(transfer: Transfer):
    # 4. Bank transfer logic
    # Authenticate sender
    if transfer.sender not in users:
        raise HTTPException(status_code=404, detail="Sender not found")
    
    # Validate recipient
    if transfer.recipient not in users:
        raise HTTPException(status_code=404, detail="Recipient not found")

    # Check if sender has enough balance
    if users[transfer.sender]["bank_balance"] < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    # Deduct amount from sender
    users[transfer.sender]["bank_balance"] -= transfer.amount
    # Add amount to recipient
    users[transfer.recipient]["bank_balance"] += transfer.amount

    return {
        "message": "Transfer successful",
        "sender_balance": users[transfer.sender]["bank_balance"],
        "recipient_balance": users[transfer.recipient]["bank_balance"]
    }
