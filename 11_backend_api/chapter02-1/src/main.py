import logging
from typing import Optional, List
from fastapi import FastAPI, Body, HTTPException, status
from pydantic import ValidationError
from book.presentation.schemas import BookCreate, BookResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("book-service")

app = FastAPI(title="도서 관리 API")

# @app.post("/books", status_code=status.HTTP_201_CREATED) # 등록
# async def create_book(
#     title: str = Body(...),
#     author: Optional[str] = Body(None),
#     price: int = Body(...)
# ):
#     try:
#         book = BookCreate(title, author, price)
#         logger.info(f"book={book}")
#     except ValidationError as err:
#         logger.err(f"검증 실패  : {err}")

books = []

@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_book(payload: BookCreate):
    logger.info(f"BookCreate : {payload}")
    books.append({
        "title":payload.title,
        "author":payload.author,
        "price":payload.price
    })

@app.get("/books", response_model=List[BookResponse])
async def get_book_all() : # 전체 책 조회 함수
    return books


# def test_fun(a, b, c, *, d, e, f):
#     # a, b, c -> 위치 매개 변수
#     # d, e, f -> 반드시 키워드 매개 변수
#     # * 를 기점으로 앞 뒤로 구분