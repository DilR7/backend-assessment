import requests
import sqlalchemy.orm as Session
from models.customer import Customer
from datetime import datetime

FLASK_API_URL = "http://mock-server:5000"

def fetch_all_customers():
    all_customers = []
    page = 1
    per_page = 10

    while True:
        response = requests.get(f"{FLASK_API_URL}/api/customers", params={"page": page, "per_page": per_page})
        if response.status_code != 200:
            print(f"Failed to fetch customers: {response.status_code}")
            break
        
        data = response.json()
        all_customers.extend(data['data'])
        
        if len(all_customers) >= data['total']:
            break
        
        page += 1

    return all_customers

def upsert_customers(db: Session, customers_data: list):
    for cust in customers_data:
        existing_customer = db.query(Customer).filter(Customer.customer_id == cust['customer_id']).first()

        if existing_customer:
            existing_customer.first_name = cust['first_name']
            existing_customer.last_name = cust['last_name']
            existing_customer.email = cust['email']
            existing_customer.phone = cust.get('phone')
            existing_customer.address = cust.get('address')
            existing_customer.date_of_birth = datetime.strptime(cust['date_of_birth'], '%Y-%m-%d').date() if cust.get('date_of_birth') else None
            existing_customer.account_balance = cust['account_balance']
        else:
            new_customer = Customer(
                customer_id=cust['customer_id'],
                first_name=cust['first_name'],
                last_name=cust['last_name'],
                email=cust['email'],
                phone=cust.get('phone'),
                address=cust.get('address'),
                date_of_birth=datetime.strptime(cust['date_of_birth'], '%Y-%m-%d').date() if cust.get('date_of_birth') else None,
                account_balance=cust['account_balance'],
                created_at=datetime.strptime(cust['created_at'], '%Y-%m-%dT%H:%M:%S')
            )
            db.add(new_customer)
    
    db.commit()
    return len(customers_data)