from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from enum import Enum


class InsuranceType(str, Enum):
    PROPERTY_CASUALTY = "property_casualty"
    LIFE = "life"
    HEALTH = "health"
    COMMERCIAL = "commercial"


class ProjectStatus(str, Enum):
    DRAFT = "draft"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str
    full_name: Optional[str] = None


class UserResponse(BaseModel):
    id: str
    email: str
    username: str
    full_name: Optional[str]
    is_active: bool
    auth_provider: str
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: Optional[str] = None


class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    insurance_type: InsuranceType


class ProjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[ProjectStatus] = None


class ProjectResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
    insurance_type: InsuranceType
    status: ProjectStatus
    owner_id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class DocumentResponse(BaseModel):
    id: str
    project_id: str
    source_type: str
    filename: Optional[str]
    s3_key: Optional[str]
    uploaded_at: datetime

    class Config:
        from_attributes = True


class ChatMessageCreate(BaseModel):
    content: str


class ChatMessageResponse(BaseModel):
    id: str
    project_id: str
    user_id: str
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True


class BRDGenerateRequest(BaseModel):
    template_type: str  # claims, underwriting, billing, policy_admin, agent_portal


class BRDResponse(BaseModel):
    id: str
    project_id: str
    template_type: str
    markdown_content: str
    generated_at: datetime
    version: str

    class Config:
        from_attributes = True
