from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class MetricCreate(BaseModel):
    business_name: str
    metric_name: str
    value: float

class MetricResponse(MetricCreate):
    id: int
    timestamp: datetime

    class Config:
        orm_mode = True

class BusinessCreate(BaseModel):
    name: str
    address: Optional[str] = None
    email: Optional[str] = None

class BusinessResponse(BusinessCreate):
    id: int
    metrics: List[MetricResponse] = []

    class Config:
        orm_mode = True