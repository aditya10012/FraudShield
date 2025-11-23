from app import process_transaction
import uuid

def test_smoke():
    tx = {
        "transaction_id": str(uuid.uuid4()),
        "account_id": "A123",
        "amount": 250.0,
        "timestamp": "2025-11-20T15:30:00",
        "merchant": "AcmeShop"
    }
    # call processing function directly
    process_transaction(tx)
    # if no exceptions and storage occurs, success (further asserts can be added)
