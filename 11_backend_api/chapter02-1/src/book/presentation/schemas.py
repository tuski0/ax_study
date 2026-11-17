from pydantic import BaseModel, Field
from typing import Optional

class BookCreate(BaseModel):
    title: str = Field(..., description="책 제목", min_length=2, max_length=100) # 최소 2자 최대 100자
    author: str = Field(..., description="저자")
    price: Optional[int] = Field(None, description="가격", gt=0)

class BookResponse(BaseModel) : 
    title: str
    author: str
    price : int 