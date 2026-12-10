from sqlalchemy.orm import Session
from models.customer_model import Customer

def GetAllCustomers(db: Session):
    return db.query(Customer).all()

def GetCustomerById(db: Session , customerId : int):
    return db.query(Customer).filter(
        Customer.CustomerId == customerId
    ).first()

def AddCustomer(db: Session , customer):
    new_customer = Customer(**customer.model_dump())
    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)
    return new_customer

def DeleteCustomer(db: Session , customerId : int):
    customer = GetCustomerById(db, customerId)
    if customer is None:
        return None
    db.delete(customer)
    db.commit()

    return customer

def UpdateCustomer(db:Session , customerId:int, customer):
    existing_customer = GetCustomerById(db,customerId)
    if existing_customer is None : 
        return None
    
    existing_customer.CustomerName = customer.CustomerName
    existing_customer.CustomerEmail = customer.CustomerEmail
    existing_customer.CustomerAge = customer.CustomerAge
    existing_customer.CustomerGender = customer.CustomerGender

    db.commit()
    db.refresh(existing_customer)

    return existing_customer