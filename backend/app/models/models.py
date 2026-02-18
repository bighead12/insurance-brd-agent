import uuid
from datetime import datetime
from sqlalchemy import (
    Column,
    String,
    DateTime,
    Text,
    Enum as SQLEnum,
    ForeignKey,
    Boolean,
)
from sqlalchemy.orm import relationship
import enum

from ..database import Base


class InsuranceType(str, enum.Enum):
    PROPERTY_CASUALTY = "property_casualty"
    LIFE = "life"
    HEALTH = "health"
    COMMERCIAL = "commercial"


class ProjectStatus(str, enum.Enum):
    DRAFT = "draft"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, index=True, nullable=False)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=True)
    full_name = Column(String)
    is_active = Column(Boolean, default=True)
    auth_provider = Column(String, default="local")  # local, microsoft, google
    created_at = Column(DateTime, default=datetime.utcnow)

    projects = relationship("Project", back_populates="owner")
    chat_messages = relationship("ChatMessage", back_populates="user")


class Project(Base):
    __tablename__ = "projects"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    description = Column(Text)
    insurance_type = Column(SQLEnum(InsuranceType), nullable=False)
    status = Column(SQLEnum(ProjectStatus), default=ProjectStatus.DRAFT)
    owner_id = Column(String, ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    owner = relationship("User", back_populates="projects")
    documents = relationship("Document", back_populates="project")
    brd_outputs = relationship("BRDOutput", back_populates="project")
    chat_messages = relationship("ChatMessage", back_populates="project")


class Document(Base):
    __tablename__ = "documents"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    project_id = Column(String, ForeignKey("projects.id"), nullable=False)
    source_type = Column(String, nullable=False)  # file, confluence, qa_session
    filename = Column(String)
    s3_key = Column(String)
    content_text = Column(Text)
    uploaded_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="documents")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    project_id = Column(String, ForeignKey("projects.id"), nullable=False)
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    role = Column(String, nullable=False)  # user, assistant
    content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    project = relationship("Project", back_populates="chat_messages")
    user = relationship("User", back_populates="chat_messages")


class BRDOutput(Base):
    __tablename__ = "brd_outputs"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    project_id = Column(String, ForeignKey("projects.id"), nullable=False)
    template_type = Column(
        String, nullable=False
    )  # claims, underwriting, billing, etc.
    markdown_content = Column(Text, nullable=False)
    generated_at = Column(DateTime, default=datetime.utcnow)
    version = Column(String, default="1.0")

    project = relationship("Project", back_populates="brd_outputs")
