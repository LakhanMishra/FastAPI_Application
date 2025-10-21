from fastapi import FastAPI
import models,Users_routes
from database import engine, SessionLocal


from fastapi import FastAPI

app = FastAPI(
    title="Users Management API",
    version="1.0.0",
    description="""
# Users Management API

Welcome to the Users Management API! This API helps you manage user information in a simple and straightforward way.

## What you can do

- Add new users with a **username**, **email**, and **password**  
- Update existing user information  
- Delete a user by their ID  
- Get a list of all users or just a limited number  
- Retrieve details of a specific user by ID  

## Input Validations

- Emails are checked to make sure they’re valid  
- Username must be between 3 and 50 characters  
- Password is required and should be secure  

## How to use

- All endpoints use JSON for input and output  
- The interactive Swagger UI is available at `/docs` for testing the API directly  
- You can see example requests and responses right in the documentation  

This API is designed to be simple, clear, and easy to use. Enjoy managing your users effortlessly! 
"""
)


# Create database tables
models.Base.metadata.create_all(engine)


app.include_router(Users_routes.router)
