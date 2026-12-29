from datetime import date, datetime
from decimal import Decimal
from uuid import UUID, uuid4
from sqlalchemy import Date, DateTime, ForeignKey, Numeric, String, Boolean, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

# User Class
class User(Base):
    __tablename__ = "users"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(100))
    password_hash: Mapped[str] = mapped_column(String)
    is_active: Mapped[bool] = mapped_column(
        Boolean, 
        default=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )


class Organization(Base):
    __tablename__ = "organizations"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    name: Mapped[str] = mapped_column(String(100))

class Plant(Base):
    __tablename__ = "plants"

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    organization_id: Mapped[UUID] = mapped_column(
        ForeignKey("organizations.id", name = 'fk_plants_organization_id'),
        index = True
        )
    name: Mapped[str] = mapped_column(String(100))

class ReadingRecord(Base):
    __tablename__ = "readings"

    # Primary and Foreign keys
    plant_id: Mapped[UUID] = mapped_column(ForeignKey("plants.id"), primary_key=True)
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

    turbidity: Mapped[Decimal | None] = mapped_column(Numeric(4, 2))
    chlorine_free: Mapped[Decimal | None] = mapped_column(Numeric(4, 2))
    chlorine_total: Mapped[Decimal | None] = mapped_column(Numeric(4, 2))
    iron: Mapped[Decimal | None] = mapped_column(Numeric(4, 3))
    manganese: Mapped[Decimal | None] = mapped_column(Numeric(4, 3))