from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.deps import require_admin
from app.db.database import get_db
from app.db.models.user import User
from app.core.roles import UserRole


router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
)

@router.patch("/users/{user_id}/role")
def update_user_role(
    user_id: int,
    role: UserRole,
    db: Session = Depends(get_db),
    admin=Depends(require_admin),
):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.role = role.value
    db.commit()

    return {"message": "Role updated", "user_id": user.id, "role": user.role}
