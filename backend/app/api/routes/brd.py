from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session

from ...database import get_db
from ...core.security import get_current_user
from ...models.models import User, Project, Document, ChatMessage, BRDOutput
from ...schemas.schemas import (
    BRDGenerateRequest,
    BRDResponse,
    ChatMessageCreate,
    ChatMessageResponse,
)
from ...strands.agent import brd_agent

router = APIRouter(prefix="/projects/{project_id}", tags=["brd"])


def collect_project_context(project_id: str, db: Session) -> dict:
    """Collect all context from a project for BRD generation."""
    project = db.query(Project).filter(Project.id == project_id).first()
    documents = db.query(Document).filter(Document.project_id == project_id).all()
    chat_messages = (
        db.query(ChatMessage)
        .filter(ChatMessage.project_id == project_id)
        .order_by(ChatMessage.created_at)
        .all()
    )

    context = {
        "project": {
            "name": project.name,
            "description": project.description,
            "insurance_type": project.insurance_type.value
            if project.insurance_type
            else "property_casualty",
        },
        "documents": [
            {"filename": doc.filename, "source_type": doc.source_type}
            for doc in documents
        ],
        "chat_history": [
            {"role": msg.role, "content": msg.content} for msg in chat_messages
        ],
    }

    return context


@router.post("/generate-brd", response_model=BRDResponse)
async def generate_brd(
    request: BRDGenerateRequest,
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
    background_tasks: BackgroundTasks = None,
):
    """Generate a BRD document for a project."""
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.owner_id == current_user.id)
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    context = collect_project_context(project_id, db)

    prompt = f"""Generate a Business Requirements Document (BRD) for the following project:

Project Name: {context["project"]["name"]}
Description: {context["project"]["description"]}
Insurance Type: {context["project"]["insurance_type"]}

Document Sources: {", ".join([d["filename"] for d in context["documents"]])}
Chat Session History: {len(context["chat_history"])} messages

Use the {request.template_type} template structure.

Please generate a comprehensive BRD with:
1. Executive Summary
2. Business Objectives
3. Stakeholder Analysis
4. Functional Requirements
5. Non-Functional Requirements
6. Compliance Requirements
7. Use Cases
8. Business Process Flows
9. Acceptance Criteria
10. Glossary

Output the complete BRD in Markdown format.
"""

    result = brd_agent(prompt)

    brd_output = BRDOutput(
        project_id=project_id,
        template_type=request.template_type,
        markdown_content=str(result),
        version="1.0",
    )
    db.add(brd_output)

    project.status = "completed"
    db.commit()
    db.refresh(brd_output)

    return brd_output


@router.get("/brd", response_model=List[BRDResponse])
def list_brd_outputs(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """List all BRD outputs for a project."""
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.owner_id == current_user.id)
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    brds = (
        db.query(BRDOutput)
        .filter(BRDOutput.project_id == project_id)
        .order_by(BRDOutput.generated_at.desc())
        .all()
    )

    return brds


@router.get("/brd/{brd_id}", response_model=BRDResponse)
def get_brd(
    project_id: str,
    brd_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get a specific BRD output."""
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.owner_id == current_user.id)
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    brd = (
        db.query(BRDOutput)
        .filter(BRDOutput.id == brd_id, BRDOutput.project_id == project_id)
        .first()
    )

    if not brd:
        raise HTTPException(status_code=404, detail="BRD not found")

    return brd


@router.post("/qa-session", response_model=dict)
def start_qa_session(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Start a new Q&A session for a project."""
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.owner_id == current_user.id)
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    project.status = "in_progress"
    db.commit()

    return {
        "session_id": project_id,
        "status": "started",
        "message": "Q&A session started. Ask me questions about your requirements.",
    }


@router.get("/qa-session/messages", response_model=List[ChatMessageResponse])
def get_qa_messages(
    project_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Get all messages from a Q&A session."""
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.owner_id == current_user.id)
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    messages = (
        db.query(ChatMessage)
        .filter(ChatMessage.project_id == project_id)
        .order_by(ChatMessage.created_at)
        .all()
    )

    return messages


@router.post("/qa-session/messages", response_model=ChatMessageResponse)
async def send_qa_message(
    project_id: str,
    message: ChatMessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Send a message in the Q&A session."""
    project = (
        db.query(Project)
        .filter(Project.id == project_id, Project.owner_id == current_user.id)
        .first()
    )

    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    user_message = ChatMessage(
        project_id=project_id,
        user_id=current_user.id,
        role="user",
        content=message.content,
    )
    db.add(user_message)
    db.commit()
    db.refresh(user_message)

    chat_history = (
        db.query(ChatMessage)
        .filter(ChatMessage.project_id == project_id)
        .order_by(ChatMessage.created_at)
        .all()
    )

    context = collect_project_context(project_id, db)

    prompt = f"""You are helping a Business Analyst gather requirements for an insurance project.

Project: {context["project"]["name"]}
Insurance Type: {context["project"]["insurance_type"]}

Conversation so far:
{chr(10).join([f"{m.role}: {m.content}" for m in chat_history])}

User's new message: {message.content}

Respond helpfully as a requirements gathering assistant. Ask clarifying questions when needed. Extract and document key requirements.
"""

    result = brd_agent(prompt)

    assistant_message = ChatMessage(
        project_id=project_id,
        user_id=current_user.id,
        role="assistant",
        content=str(result),
    )
    db.add(assistant_message)
    db.commit()
    db.refresh(assistant_message)

    return assistant_message
