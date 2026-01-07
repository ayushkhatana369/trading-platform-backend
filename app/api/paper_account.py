from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.services.paper_account import PaperAccountService
from app.core.deps import get_current_user
from app.db.models.user import User

router = APIRouter(
    prefix="/paper",
    tags=["Paper Trading"],
)


@router.post("/account")
def create_paper_account(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    account = PaperAccountService.create_account(
        db=db,
        user_id=current_user.id,
    )
    return account


@router.get("/account")
def get_paper_account(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    account = PaperAccountService.get_account(
        db=db,
        user_id=current_user.id,
    )

    if not account:
        raise HTTPException(
            status_code=404,
            detail="Paper account not found",
        )

    return account
