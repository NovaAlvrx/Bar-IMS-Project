# main.py - FastAPI application for Bar Inventory System backend
# This file sets up the FastAPI app, database connection, middleware, dependencies, and API routes.

# ---------------------------
# Standard Library Imports
# ---------------------------

# ---------------------------
# Third-Party Imports
# ---------------------------
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware

# ---------------------------
# Local Imports
# ---------------------------
import models, schemas, crud
from database import engine, SessionLocal

# ---------------------------
# Database Setup
# ---------------------------
# Create all database tables based on models metadata
models.Base.metadata.create_all(bind=engine)

# ---------------------------
# FastAPI Application Setup
# ---------------------------
app = FastAPI()

# ---------------------------
# Middleware Configuration
# ---------------------------
# Configure CORS middleware to allow requests from frontend running on localhost:5173
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Frontend origin
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# ---------------------------
# Dependency Injection
# ---------------------------
# Dependency to create and close a new database session for each request
def get_db():
    db = SessionLocal()  # Create new SQLAlchemy session
    try:
        yield db
    finally:
        db.close()  # Close session after request is done

# ---------------------------
# Root Route
# ---------------------------
@app.get("/")
def read_root():
    return {"message": "Welcome to the Bar Inventory System!"}

# ---------------------------
# Product Routes
# ---------------------------
@app.get("/products")
def read_products(db: Session = Depends(get_db)):
    # Retrieve all products from the database
    return crud.get_products(db)

@app.post("/products")
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    # Create a new product in the database
    return crud.create_product(db, product)

@app.put("/products/{product_id}")
def update_product(product_id: int, product: schemas.ProductCreate, db: Session = Depends(get_db)):
    # Update an existing product by ID
    updated = crud.update_product(db, product_id, product)
    if updated is None:
        # Raise 404 error if product not found
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    # Delete a product by ID
    deleted = crud.delete_product(db, product_id)
    if deleted is None:
        # Raise 404 error if product not found
        raise HTTPException(status_code=404, detail="Product not found")
    return deleted

"""
Backend: source venv/bin/activate ----> uvicorn main:app --reload
Frontend: npm run dev
"""