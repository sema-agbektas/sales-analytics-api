from sqlalchemy import Column, Integer, Numeric, DateTime, ForeignKey, String, Index
from sqlalchemy.sql import func
from app.database import Base

class Sale(Base):
    __tablename__ = "sales"

    id =Column(Integer, primary_key=True, index=True)
    amount = Column(Numeric(12, 2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    user_id= Column(Integer, ForeignKey("users.id"), nullable=False)
    category=Column(String,nullable=True)
    __table_args__ = (
        Index("ix_sales_user_id_created_at", "user_id", "created_at", "id"),
    )