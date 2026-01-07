from sqlalchemy.orm import Session

from app.db.models.paper_account import PaperAccount


class PaperAccountService:

    @staticmethod
    def create_account(db: Session, user_id: int) -> PaperAccount:
        existing = (
            db.query(PaperAccount)
            .filter(PaperAccount.user_id == user_id)
            .first()
        )

        if existing:
            return existing

        account = PaperAccount(user_id=user_id)
        db.add(account)
        db.commit()
        db.refresh(account)
        return account

    @staticmethod
    def get_account(db: Session, user_id: int) -> PaperAccount | None:
        return (
            db.query(PaperAccount)
            .filter(PaperAccount.user_id == user_id)
            .first()
        )
