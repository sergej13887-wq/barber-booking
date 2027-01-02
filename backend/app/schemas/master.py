
from pydantic import BaseModel, ConfigDict, Field


class MasterBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    specialization: str = Field(min_length=2, max_length=100)
    description: str | None = None
    experience: int = Field(default=0, ge=0)
    photo: str | None = None


class MasterCreate(MasterBase):
    pass


class MasterUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    specialization: str | None = Field(default=None, min_length=2, max_length=100)
    description: str | None = None
    experience: int | None = Field(default=None, ge=0)
    photo: str | None = None
    is_active: bool | None = None


class MasterResponse(MasterBase):
    id: int
    is_active: bool

    model_config = ConfigDict(from_attributes=True)
