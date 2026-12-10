
from decimal import Decimal
from operator import gt
from operator import gt
from pydantic import BaseModel,Field
from datetime import datetime
from typing import Optional

# Temel Sale şeması
class SaleBase(BaseModel):
   amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
# Create işlemi için - sadece gerekli alanlar
class SaleCreate(SaleBase):
    category: Optional[str] = None

class SaleResponse(SaleBase):
    id: int
    created_at: datetime
    user_id: int
    category: Optional[str] = None
    
    class Config:
        from_attributes = True