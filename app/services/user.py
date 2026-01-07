from sqlalchemy.orm import Session

from app.db.models.user import User
from app.core.security import hash_password
from app.core.roles import UserRole


class UserService:

    @staticmethod
    def create_user(db: Session, email: str, password: str) -> User:
        existing = db.query(User).filter(User.email == email).first()
        if existing:
            raise ValueError("Email already registered")

        user = User(
            email=email,
            hashed_password=hash_password(password),
            role=UserRole.transfer.value,
            is_active=True,
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user
