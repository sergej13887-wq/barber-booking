from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import or_

from app.core.database import get_db
from app.api.deps import get_current_admin
from app.models.service import Service
from app.schemas.service import (
    ServiceCreate,
    ServiceUpdate,
    ServiceResponse,
)


router = APIRouter(prefix="/api/services", tags=["Услуги"])


@router.get("/", response_model=list[ServiceResponse])
def get_services(
    search: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Service)

    if search:
        word = search.strip().lower()

        query = query.filter(
            or_(
                Service.name.ilike(f"%{word}%"),
                Service.description.ilike(f"%{word}%"),
                Service.name.ilike(f"%{word[:-1]}%"),
                Service.description.ilike(f"%{word[:-1]}%"),
            )
        )

    return query.all()


@router.get("/{service_id}", response_model=ServiceResponse)
def get_service(
    service_id: int,
    db: Session = Depends(get_db),
):
    service = db.query(Service).filter(Service.id == service_id).first()

    if not service:
        raise HTTPException(
            status_code=404,
            detail="Услуга не найдена",
        )

    return service


@router.post(
    "/",
    response_model=ServiceResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_service(
    data: ServiceCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    service = Service(**data.model_dump())

    db.add(service)
    db.commit()
    db.refresh(service)

    return service


@router.patch("/{service_id}", response_model=ServiceResponse)
def update_service(
    service_id: int,
    data: ServiceUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    service = db.query(Service).filter(Service.id == service_id).first()

    if not service:
        raise HTTPException(status_code=404, detail="Услуга не найдена")

    update_data = data.model_dump(exclude_unset=True, exclude_none=True)

    for key, value in update_data.items():
        setattr(service, key, value)

    db.commit()
    db.refresh(service)

    return service


@router.delete("/{service_id}")
def delete_service(
    service_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    service = db.query(Service).filter(Service.id == service_id).first()

    if not service:
        raise HTTPException(status_code=404, detail="Услуга не найдена")

    db.delete(service)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Нельзя удалить услугу: она используется в записях или связана с мастерами",
        )

    return {"message": "Услуга успешно удалена"}
