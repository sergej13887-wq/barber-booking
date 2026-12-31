
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import get_db
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)
from app.models.user import User
from app.schemas.auth import (
    UserRegister,
    UserLogin,
    UserResponse,
    AuthResponse,
)
from app.api.deps import get_current_user


router = APIRouter(prefix="/api/auth", tags=["Авторизация"])


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    data: UserRegister,
    db: Session = Depends(get_db),
):
    """Регистрирует нового пользователя."""

    existing_user = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Пользователь с таким email уже существует",
        )

    user = User(
        name=data.name,
        email=str(data.email),
        hashed_password=hash_password(data.password),
        phone=data.phone,
    )

    db.add(user)

    try:
        db.commit()
        db.refresh(user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Не удалось создать пользователя",
        )

    token = create_access_token(user.id)

    return AuthResponse(
        access_token=token,
        user=user,
    )


@router.post("/login", response_model=AuthResponse)
def login(
    data: UserLogin,
    db: Session = Depends(get_db),
):
    """Выполняет вход пользователя."""

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user or not verify_password(
        data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=401,
            detail="Неверный email или пароль",
        )

    token = create_access_token(user.id)

    return AuthResponse(
        access_token=token,
        user=user,
    )


@router.get("/me", response_model=UserResponse)
def get_me(
    current_user: User = Depends(get_current_user),
):
    """Возвращает данные авторизованного пользователя."""

    return current_user

