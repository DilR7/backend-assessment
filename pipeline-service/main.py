from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db, Base, engine
from models.customer import Customer
from services.ingestion import fetch_all_customers, upsert_customers

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("api/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/ingest")
def ingest_customers(db: Session = Depends(get_db)):
    try:
        customers_data = fetch_all_customers()
        count = upsert_customers(db, customers_data)
        return {"message": f"Successfully ingested {count} customers."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/api/customers")
def get_customers(page: int = 1, per_page: int = 10, db: Session = Depends(get_db)):
    offset = (page - 1) * per_page
    total_customers = db.query(Customer).count()
    customers = db.query(Customer).offset(offset).limit(per_page).all()

    return {
        "data": [
            {
                "customer_id": cust.customer_id,
                "first_name": cust.first_name,
                "last_name": cust.last_name,
                "email": cust.email,
                "phone": cust.phone,
                "address": cust.address,
                "date_of_birth": cust.date_of_birth.isoformat() if cust.date_of_birth else None,
                "account_balance": float(cust.account_balance),
                "created_at": cust.created_at.isoformat()
            } for cust in customers
        ],
        "page": page,
        "per_page": per_page,
        "total": total_customers
    }

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str, db: Session = Depends(get_db)):
    customer = db.query(Customer).filter(Customer.customer_id == customer_id).first()
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    
    return {
        "customer_id": customer.customer_id,
        "first_name": customer.first_name,
        "last_name": customer.last_name,
        "email": customer.email,
        "phone": customer.phone,
        "address": customer.address,
        "date_of_birth": str(customer.date_of_birth) if customer.date_of_birth else None,
        "account_balance": float(customer.account_balance) if customer.account_balance else None,
        "created_at": str(customer.created_at) if customer.created_at else None,
    }