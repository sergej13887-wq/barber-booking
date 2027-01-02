from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.api.deps import get_current_admin
from app.models.master import Master
from app.schemas.master import MasterCreate, MasterUpdate, MasterResponse


router = APIRouter(prefix="/api/masters", tags=["Мастера"])


@router.get("/", response_model=list[MasterResponse])
def get_masters(
    search: str | None = None,
    specialization: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Master).filter(Master.is_active == True)

    if search:
        query = query.filter(Master.name.ilike(f"%{search}%"))

    if specialization:
        query = query.filter(
            Master.specialization.ilike(f"%{specialization}%")
        )

    return query.all()


@router.get("/{master_id}", response_model=MasterResponse)
def get_master(master_id: int, db: Session = Depends(get_db)):
    master = db.query(Master).filter(
        Master.id == master_id,
        Master.is_active == True
    ).first()

    if not master:
        raise HTTPException(
            status_code=404,
            detail="Мастер не найден"
        )

    return master


@router.post(
    "/",
    response_model=MasterResponse,
    status_code=status.HTTP_201_CREATED
)
def create_master(
    data: MasterCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    master = Master(**data.model_dump())

    db.add(master)
    db.commit()
    db.refresh(master)

    return master


@router.patch("/{master_id}", response_model=MasterResponse)
def update_master(
    master_id: int,
    data: MasterUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    master = db.query(Master).filter(Master.id == master_id).first()

    if not master:
        raise HTTPException(status_code=404, detail="Мастер не найден")

    update_data = data.model_dump(exclude_unset=True, exclude_none=True)

    for key, value in update_data.items():
        setattr(master, key, value)

    db.commit()
    db.refresh(master)

    return master


@router.delete("/{master_id}")
def delete_master(
    master_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin),
):
    master = db.query(Master).filter(Master.id == master_id).first()

    if not master:
        raise HTTPException(status_code=404, detail="Мастер не найден")

    master.is_active = False
    db.commit()

    return {"message": "Мастер деактивирован"}