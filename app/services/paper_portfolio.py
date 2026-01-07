from sqlalchemy.orm import Session

from app.db.models.paper_account import PaperAccount
from app.db.models.paper_position import PaperPosition
from app.services.market_data import MarketDataService


class PaperPortfolioService:

    @staticmethod
    def get_portfolio_summary(db: Session, user_id: int):
        account = (
            db.query(PaperAccount)
            .filter(PaperAccount.user_id == user_id)
            .first()
        )

        if not account:
            raise ValueError("Paper account not found")

        positions = (
            db.query(PaperPosition)
            .filter(PaperPosition.user_id == user_id)
            .all()
        )

        total_positions_value = 0.0
        total_unrealized_pnl = 0.0
        position_summaries = []

        for pos in positions:
            market_price = MarketDataService.get_latest_price(pos.symbol)

            position_value = pos.quantity * market_price
            unrealized_pnl = (market_price - pos.average_price) * pos.quantity

            total_positions_value += position_value
            total_unrealized_pnl += unrealized_pnl

            position_summaries.append({
                "symbol": pos.symbol,
                "quantity": pos.quantity,
                "average_price": pos.average_price,
                "market_price": market_price,
                "unrealized_pnl": unrealized_pnl,
            })

        total_equity = account.cash_balance + total_positions_value

        return {
            "cash_balance": account.cash_balance,
            "total_positions_value": total_positions_value,
            "total_unrealized_pnl": total_unrealized_pnl,
            "total_equity": total_equity,
            "positions": position_summaries,
        }
