from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.paper_order import PaperOrderCreate, PaperOrderOut
from app.services.paper_order import PaperOrderService
from app.core.deps import get_current_user
from app.db.models.user import User

router = APIRouter(
    prefix="/paper/orders",
    tags=["Paper Trading"],
)


@router.post("/", response_model=PaperOrderOut)
def place_paper_order(
    payload: PaperOrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return PaperOrderService.place_order(
        db=db,
        user_id=current_user.id,
        symbol=payload.symbol,
        side=payload.side,
        quantity=payload.quantity,
        price=payload.price,
    )
