from fastapi import APIRouter, Depends, status, HTTPException, Query
from sqlalchemy.orm import Session
import models, schemas
from database import get_db


router = APIRouter(prefix="/users")

# Create a new user
@router.post("/user", status_code=status.HTTP_201_CREATED, tags=["CREATE USER"])
def create_user(request: schemas.User, db: Session = Depends(get_db)):
    new_user = models.User(id=request.id,username=request.username, email=request.email, password=request.password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# Delete a user by id
@router.delete("/user/{id}", status_code=status.HTTP_204_NO_CONTENT,  tags=["DELETE USER BY ID"])
def delete_user_by_id(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id)
    if not user.first():
        raise HTTPException(status_code=404, detail=f"User with id {id} not found")
    user.delete(synchronize_session=False)
    db.commit()
    return {"message": "User deleted successfully"}


# Update a user by id
@router.put("/user/{id}", status_code=status.HTTP_202_ACCEPTED,  tags=["UPDATE USER BY ID"])
def update_user_by_id(id: int, request: schemas.User, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id)
    if not user.first():
        raise HTTPException(status_code=404, detail=f"User with id {id} not found")
    user.update(request.dict())
    db.commit()
    return {"message": "User updated successfully"}


# Get all users or limit by query parameter
@router.get("/user",  tags=["READ USER WITH LIMIT"])
def read_all_users(limit: int = Query(None, description="Limit number of users"), db: Session = Depends(get_db)):
    query = db.query(models.User)
    users = query.limit(limit).all() if limit else query.all()
    return users


# Get user by id
@router.get("/user/{id}",  tags=["READ USER BY ID"])
def read_user_by_id(id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail=f"User with id {id} not found")
    return user
