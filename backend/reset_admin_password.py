from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.user import User

db = SessionLocal()

try:
    email = input("Email администратора: ")
    new_password = input("Новый пароль: ")

    user = db.query(User).filter(User.email == email).first()

    if not user:
        print("Пользователь не найден")
    else:
        user.hashed_password = hash_password(new_password)
        user.role = "admin"
        db.commit()
        print("Пароль изменён. Роль admin сохранена.")
finally:
    db.close()