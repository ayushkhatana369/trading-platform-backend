from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.core.deps import get_current_user
from app.db.models.user import User
from app.schemas.paper_portfolio import PortfolioSummaryOut
from app.services.paper_portfolio import PaperPortfolioService

router = APIRouter(
    prefix="/paper/portfolio",
    tags=["Paper Trading"],
)


@router.get("/summary", response_model=PortfolioSummaryOut)
def get_portfolio_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return PaperPortfolioService.get_portfolio_summary(
        db=db,
        user_id=current_user.id,
    )
