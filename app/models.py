from datetime import date, datetime
from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Plant(Base):
    __tablename__ = "plants"

    id: Mapped[str] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

class ReadingRecord(Base):
    __tablename__ = "readings"

    # Primary and Foreign keys
    plant_id: Mapped[str] = mapped_column(ForeignKey("plants.id"), primary_key=True)
    reading_date: Mapped[date] = mapped_column(Date, primary_key=True)

    # Time of creation and last update
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    turbidity: Mapped[float | None] = mapped_column(Numeric(4, 2), nullable=True)
    chlorine_free: Mapped[float | None] = mapped_column(Numeric(4, 2), nullable=True)
    chlorine_total: Mapped[float | None] = mapped_column(Numeric(4, 2), nullable=True)
    iron: Mapped[float | None] = mapped_column(Numeric(4, 3), nullable=True)
    manganese: Mapped[float | None] = mapped_column(Numeric(4, 3), nullable=True)