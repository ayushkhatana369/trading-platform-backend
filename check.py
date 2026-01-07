from app.db.database import SessionLocal
from app.db.models.user import User

db = SessionLocal()
print(db.query(User).all())
