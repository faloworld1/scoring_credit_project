# api/schemas.py
from pydantic import BaseModel

class CreditRequest(BaseModel):
    AMT_CREDIT: float
    AMT_INCOME_TOTAL: float
    AMT_ANNUITY: float
    AMT_GOODS_PRICE: float
    DAYS_BIRTH: int
    DAYS_EMPLOYED: int
    CNT_FAM_MEMBERS: float

class CreditResponse(BaseModel):
    probability_default: float
    score: int
    decision: str