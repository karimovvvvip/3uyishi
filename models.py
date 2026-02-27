from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer
from database import Base
from typing import Optional

class Car(Base):
    __tablename__ = 'cars'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150))
    color: Mapped[Optional[str]] = mapped_column(nullable=True)
    price: Mapped[int] = mapped_column(Integer)
    year: Mapped[int] = mapped_column(Integer)

    def __str__(self):
        return (f"IDsi -> {self.id},"
                f"Nomi ->{self.name}")