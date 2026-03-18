from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from typing import List
import os
from dotenv import load_dotenv

from app import models, schemas, crud, database
from app.auth import create_access_token, verify_token, get_password_hash, verify_password

load_dotenv()

app = FastAPI(
    title="Todo Management API",
    description="A complete Todo Management API with JWT authentication, PostgreSQL database, and AWS deployment ready",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

security = HTTPBearer()

# Dependency to get database session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
async def startup_event():
    # Create tables if they don't exist
    models.Base.metadata.create_all(bind=database.engine)

@app.get("/")
async def root():
    return {"message": "Todo Management API is running!"}

@app.post("/auth/register", response_model=schemas.UserResponse)
async def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.post("/auth/login")
async def login_user(user: schemas.UserLogin, db: Session = Depends(get_db)):
    """Login user and return JWT token"""
    db_user = crud.get_user_by_email(db, email=user.email)
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(data={"sub": db_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/todos/", response_model=List[schemas.TodoResponse])
async def get_todos(
    skip: int = 0, 
    limit: int = 100,
    db: Session = Depends(get_db),
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Get all todos for the authenticated user"""
    user = verify_token(credentials.credentials, db)
    todos = crud.get_todos(db, user_id=user.id, skip=skip, limit=limit)
    return todos

@app.post("/todos/", response_model=schemas.TodoResponse)
async def create_todo(
    todo: schemas.TodoCreate,
    db: Session = Depends(get_db),
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Create a new todo for the authenticated user"""
    user = verify_token(credentials.credentials, db)
    return crud.create_todo(db=db, todo=todo, user_id=user.id)

@app.get("/todos/{todo_id}", response_model=schemas.TodoResponse)
async def get_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Get a specific todo by ID"""
    user = verify_token(credentials.credentials, db)
    db_todo = crud.get_todo(db, todo_id=todo_id, user_id=user.id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo

@app.put("/todos/{todo_id}", response_model=schemas.TodoResponse)
async def update_todo(
    todo_id: int,
    todo: schemas.TodoUpdate,
    db: Session = Depends(get_db),
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Update a specific todo"""
    user = verify_token(credentials.credentials, db)
    db_todo = crud.get_todo(db, todo_id=todo_id, user_id=user.id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    return crud.update_todo(db=db, todo_id=todo_id, todo=todo, user_id=user.id)

@app.delete("/todos/{todo_id}", response_model=schemas.TodoResponse)
async def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db),
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """Delete a specific todo"""
    user = verify_token(credentials.credentials, db)
    db_todo = crud.get_todo(db, todo_id=todo_id, user_id=user.id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    return crud.delete_todo(db=db, todo_id=todo_id, user_id=user.id)