from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.models import User, Workflow
from app.db.session import get_db
from app.schemas.workflow import WorkflowCreate, WorkflowRead, WorkflowUpdate

router = APIRouter(prefix="/workflows", tags=["workflows"])


def get_owned_workflow(workflow_id: int, db: Session, user: User) -> Workflow:
    """Fetch a workflow only if it belongs to `user`; otherwise 404."""
    workflow = db.scalar(
        select(Workflow).where(
            Workflow.id == workflow_id, Workflow.owner_id == user.id
        )
    )
    if workflow is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Workflow not found")
    return workflow


@router.post("", response_model=WorkflowRead, status_code=status.HTTP_201_CREATED)
def create_workflow(
    payload: WorkflowCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> Workflow:
    workflow = Workflow(
        owner_id=current_user.id,
        name=payload.name,
        description=payload.description,
    )
    db.add(workflow)
    db.commit()
    db.refresh(workflow)
    return workflow


@router.get("", response_model=list[WorkflowRead])
def list_workflows(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
) -> list[Workflow]:
    stmt = (
        select(Workflow)
        .where(Workflow.owner_id == current_user.id)
        .order_by(Workflow.created_at.desc(), Workflow.id.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(stmt))