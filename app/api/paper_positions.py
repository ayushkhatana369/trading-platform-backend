from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.deps import get_current_user
from app.db.models.user import User
from app.db.models.paper_position import PaperPosition
from app.schemas.paper_position import PaperPositionOut

router = APIRouter(
    prefix="/paper/positions",
    tags=["Paper Trading"],
)


@router.get("/", response_model=list[PaperPositionOut])
def get_positions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(PaperPosition)
        .filter(PaperPosition.user_id == current_user.id)
        .all()
    )
