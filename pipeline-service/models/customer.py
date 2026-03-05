from sqlalchemy import Column, String, Text, Date, DECIMAL, TIMESTAMP
from database import Base

class Customer(Base):
    __tablename__ = 'customers'

    customer_id = Column(String(50), primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    phone = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    date_of_birth = Column(Date, nullable=True)
    account_balance = Column(DECIMAL(15, 2), default=0.00)
    created_at = Column(TIMESTAMP, nullable=False)