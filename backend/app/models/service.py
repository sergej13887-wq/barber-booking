
from sqlalchemy import Column, Integer, String, Text, Numeric, Table, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


master_services = Table(
    "master_services",
    Base.metadata,
    Column("master_id", Integer, ForeignKey("masters.id"), primary_key=True),
    Column("service_id", Integer, ForeignKey("services.id"), primary_key=True),
)


class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    price = Column(Numeric(10, 2), nullable=False)
    duration = Column(Integer, nullable=False)

    masters = relationship(
        "Master",
        secondary=master_services,
        back_populates="services"
    )
    appointments = relationship("Appointment", back_populates="service")

