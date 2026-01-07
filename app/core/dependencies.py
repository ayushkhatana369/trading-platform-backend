from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models.user import User
from app.core.security import decode_access_token


def get_current_user(
    token: str = Depends(decode_access_token),
    db: Session = Depends(get_db),
) -> User:
    user = db.query(User).filter(User.id == int(token["sub"])).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )

    return user


def admin_only(user: User = Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
    return user


def trader_only(user: User = Depends(get_current_user)):
    if user.role not in ("admin", "trader"):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Trader access required",
        )
    return user


def viewer_readonly(user: User = Depends(get_current_user)):
    return user
