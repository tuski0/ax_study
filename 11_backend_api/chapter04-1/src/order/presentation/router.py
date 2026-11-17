"""
GET /v1/order -> 주문 목록
GET /v1/order/{id} -> 주문 상세보기
PATCH /v1/order/{id}/change -> 주문 상태 변경, Body{
status: ....}
"""

import logging
from fastapi import APIRouter, Path, Body, Header, HTTPException, Depends

logger = logging.getLogger("TEST")


# 요청 헤더명 X-TOKEN
def verify_secret_token(x_token: str | None = Header(None)):
  if x_token != "secret":
    raise HTTPException(status_code=403, detail="토큰이 잘못되었습니다.")

router = APIRouter(prefix="/v1/order", tags=["주문", "태그1"], dependencies=[Depends(verify_secret_token)])

def test_fun():
  logger.warning("test_fun() 호출")
  return "test_fun"

# GET /v1/order
@router.get("", description="주문 목록")
async def get_orders():
  pass

# GET /v1/order{id}
@router.get("/{id}", description="주문 상세")
async def get_order_view(
  id : int = Path(description="주문 번호")
):
  pass

# PATCH /v1/order/{id}/change -> 주문 상태 변경
@router.patch("/{id}/change", description="주문 상태 변경")
async def change_order(
  id: int = Path(description="주문 번호"),
  status: str = Body(description="변경할 주문 상태")
):
  pass