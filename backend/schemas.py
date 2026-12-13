from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# --- User Auth Schemas ---
class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse


# --- Client / Lead CRM Schemas ---
class ClientCreate(BaseModel):
    business_name: str
    contact_person: str
    phone: str
    service_type: Optional[str] = "Website + WhatsApp Integration"
    deal_value: Optional[int] = 0
    status: Optional[str] = "New Lead"
    notes: Optional[str] = ""


class ClientUpdate(BaseModel):
    business_name: Optional[str] = None
    contact_person: Optional[str] = None
    phone: Optional[str] = None
    service_type: Optional[str] = None
    deal_value: Optional[int] = None
    status: Optional[str] = None
    notes: Optional[str] = None


class ClientResponse(BaseModel):
    id: int
    business_name: str
    contact_person: str
    phone: str
    service_type: str
    deal_value: int
    status: str
    notes: str
    created_at: datetime
    owner_id: int

    class Config:
        from_attributes = True