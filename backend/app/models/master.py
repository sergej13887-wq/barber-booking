
from sqlalchemy import Column, Integer, String, Text, Boolean
from sqlalchemy.orm import relationship

from app.core.database import Base


class Master(Base):
    __tablename__ = "masters"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    specialization = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    experience = Column(Integer, default=0)
    photo = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True)

    appointments = relationship("Appointment", back_populates="master")
    favorites = relationship("Favorite", back_populates="master")
    reviews = relationship("Review", back_populates="master")
    services = relationship(
        "Service",
        secondary="master_services",
        back_populates="masters"
    )

