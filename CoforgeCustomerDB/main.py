from fastapi import FastAPI , HTTPException
from sqlalchemy.exc import IntergrityError

from config.database import Base, engine, SessionLocal
from models.customer_model import Customer
# from config.logging_config import logger

from schemas.customer_schema import(
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse
)

from services import customer_service as service
app = FastAPI(
    title = "Coforge Customer Management API",
    version ="1.0.0",
)

Base.metadata.create_all(bind = engine)

@app.get("/")
def home():
    return {"message" : "Welcome to Coforge Customer Management API"}


# GET ALL CUSTOMERS
@app.get("/customers", response_model=list[CustomerResponse])
def GetAllCustomers():
    # logger.info("GetAllCustomers API called")
 
    db = SessionLocal()
 
    try:
        customers = service.GetAllCustomers(db)
        # logger.info(f"Successfully retrieved %s customers {len(customers)}",)
        return customers
 
    finally:
        db.close()
 
 
# 2. GET CUSTOMER BY ID
@app.get("/customers/{customerId}", response_model=CustomerResponse)
def GetCustomerById(customerId: int):
 
    db = SessionLocal()
 
    try:
        customer = service.GetCustomerById(db, customerId)
 
        if customer is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )
 
        return customer
 
    finally:
        db.close()
 
 
# 3. ADD CUSTOMER
@app.post(
    "/customers",
    response_model=CustomerResponse,
    status_code=201
)
def AddCustomer(customer: CustomerCreate):
 
    db = SessionLocal()
 
    try:
        new_customer = service.AddCustomer(db, customer)
        return new_customer
 
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Customer email already exists"
        )
 
    finally:
        db.close()
 
 
# 4. DELETE CUSTOMER
@app.delete("/customers/{customerId}")
def DeleteCustomer(customerId: int):
 
    db = SessionLocal()
 
    try:
        customer = service.DeleteCustomer(db, customerId)
 
        if customer is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )
 
        return {
            "message": "Customer deleted successfully"
        }
 
    finally:
        db.close()
 
 
# 5. UPDATE CUSTOMER
@app.put(
    "/customers/{customerId}",
    response_model=CustomerResponse
)
def UpdateCustomer(
    customerId: int,
    customer: CustomerUpdate
):
 
    db = SessionLocal()
 
    try:
        updated_customer = service.UpdateCustomer(
            db,
            customerId,
            customer
        )
 
        if updated_customer is None:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )
 
        return updated_customer
 
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Customer email already exists"
        )
 
    finally:
        db.close()
