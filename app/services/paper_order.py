from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.db.models.paper_account import PaperAccount
from app.db.models.paper_order import PaperOrder
from app.db.models.paper_position import PaperPosition

class PaperOrderService:

  @staticmethod
  def place_order(
    db: Session,
    user_id: int,
    symbol: str,
    side: str,
    quantity: int,
    price: float,
):
    account = (
        db.query(PaperAccount)
        .filter(PaperAccount.user_id == user_id)
        .first()
    )

    if not account:
        raise HTTPException(status_code=400, detail="Paper account not found")

    position = (
        db.query(PaperPosition)
        .filter(
            PaperPosition.user_id == user_id,
            PaperPosition.symbol == symbol,
        )
        .first()
    )

    cost = quantity * price

    # ---------------- BUY ----------------
    if side == "BUY":
        if account.cash_balance < cost:
            raise HTTPException(status_code=400, detail="Insufficient balance")

        account.cash_balance -= cost

        if not position:
            position = PaperPosition(
                user_id=user_id,
                symbol=symbol,
                quantity=quantity,
                average_price=price,
            )
            db.add(position)
        else:
            total_cost = (position.quantity * position.average_price) + cost
            position.quantity += quantity
            position.average_price = total_cost / position.quantity

    # ---------------- SELL ----------------
    if side == "SELL":
        if not position or position.quantity < quantity:
            raise HTTPException(
                status_code=400,
                detail="Not enough shares to sell",
            )

        account.cash_balance += cost
        position.quantity -= quantity

        if position.quantity == 0:
            position.average_price = 0.0

    order = PaperOrder(
        user_id=user_id,
        symbol=symbol,
        side=side,
        quantity=quantity,
        price=price,
    )

    db.add(order)
    db.commit()
    db.refresh(order)

    return order
