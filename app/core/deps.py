from fastapi import Depends, HTTPException, status
from app.core.security import decode_access_token
from app.db.database import get_db
from app.db.models.user import User
from sqlalchemy.orm import Session
from app.core.roles import UserRole

def get_current_user(
    token: str = Depends(decode_access_token),
    db: Session = Depends(get_db),
):
    user_id = token.get("sub")
    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).get(int(user_id))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    return user

def require_admin(user = Depends(get_current_user)):
    if user.role != UserRole.admin.value:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required",
        )
    return user