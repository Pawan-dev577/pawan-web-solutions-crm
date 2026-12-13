from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
import auth
from database import engine, get_db

# Database mein saari tables (users, clients) automatic create karo
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Pawan Web Solutions CRM API",
    description="Production-grade Full-Stack CRM with JWT Auth & SQLAlchemy",
    version="2.0.0",
)

# React Frontend ko Backend se connect karne ke liye CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "online", "message": "Pawan Web Solutions CRM API v2.0 is live!"}


# --- 1. AUTHENTICATION ROUTES (Signup & Login) ---
@app.post("/api/auth/signup", response_model=schemas.UserResponse, status_code=201)
def signup(user_data: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Ye email pehle se registered hai.")

    new_user = models.User(
        full_name=user_data.full_name,
        email=user_data.email,
        hashed_password=auth.hash_password(user_data.password),
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.post("/api/auth/login", response_model=schemas.Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Galat email ya password.",
        )

    access_token = auth.create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer", "user": user}


# --- 2. PROTECTED CLIENT CRM ROUTES (Sirf Logged-in User ke liye) ---
@app.post("/api/clients", response_model=schemas.ClientResponse, status_code=201)
def create_client(
    client_data: schemas.ClientCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    new_client = models.Client(**client_data.model_dump(), owner_id=current_user.id)
    db.add(new_client)
    db.commit()
    db.refresh(new_client)
    return new_client


@app.get("/api/clients", response_model=List[schemas.ClientResponse])
def get_all_clients(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    return (
        db.query(models.Client)
        .filter(models.Client.owner_id == current_user.id)
        .order_by(models.Client.id.desc())
        .all()
    )


@app.put("/api/clients/{client_id}", response_model=schemas.ClientResponse)
def update_client(
    client_id: int,
    updates: schemas.ClientUpdate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    client = (
        db.query(models.Client)
        .filter(models.Client.id == client_id, models.Client.owner_id == current_user.id)
        .first()
    )
    if not client:
        raise HTTPException(status_code=404, detail="Client nahi mila.")

    for key, value in updates.model_dump(exclude_unset=True).items():
        setattr(client, key, value)

    db.commit()
    db.refresh(client)
    return client


@app.delete("/api/clients/{client_id}")
def delete_client(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    client = (
        db.query(models.Client)
        .filter(models.Client.id == client_id, models.Client.owner_id == current_user.id)
        .first()
    )
    if not client:
        raise HTTPException(status_code=404, detail="Client nahi mila.")

    db.delete(client)
    db.commit()
    return {"message": "Client successfully delete ho gaya."}


@app.get("/api/dashboard/stats")
def get_dashboard_stats(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user),
):
    clients = (
        db.query(models.Client).filter(models.Client.owner_id == current_user.id).all()
    )
    total_leads = len(clients)
    closed_deals = sum(1 for c in clients if c.status == "Closed")
    total_revenue = sum(c.deal_value for c in clients if c.status == "Closed")
    pipeline_value = sum(c.deal_value for c in clients if c.status != "Lost")

    return {
        "total_leads": total_leads,
        "closed_deals": closed_deals,
        "total_revenue": total_revenue,
        "pipeline_value": pipeline_value,
    }