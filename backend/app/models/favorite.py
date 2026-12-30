
from sqlalchemy import Column, Integer, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship

from app.core.database import Base


class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    master_id = Column(Integer, ForeignKey("masters.id"), nullable=False)

    __table_args__ = (
        UniqueConstraint("user_id", "master_id", name="unique_user_master"),
    )

    user = relationship("User", back_populates="favorites")
    master = relationship("Master", back_populates="favorites")

