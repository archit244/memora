import uuid

from sqlalchemy import Uuid,String
from sqlalchemy.orm import Mapped,mapped_column 

from app.db.base import Base

class Project(Base):
    __tablename__="projects"

    id: Mapped[uuid.UUID]=mapped_column(
        primary_key=True,
        default=uuid.uuid4
    )
    source_id: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )
    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

