from sqlalchemy import String, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from .db import Base

class CvParsed(Base):
    __tablename__ = "cv_parsed"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    filename: Mapped[str] = mapped_column(String(255))
    raw_text: Mapped[str] = mapped_column(Text)

    full_name: Mapped[str] = mapped_column(String(255), default="")
    email: Mapped[str] = mapped_column(String(255), default="")
    phone: Mapped[str] = mapped_column(String(80), default="")
    location: Mapped[str] = mapped_column(String(255), default="")

    skills: Mapped[str] = mapped_column(Text, default="")  # stocké en "a,b,c"
    created_at: Mapped[str] = mapped_column(DateTime(timezone=True), server_default=func.now())
