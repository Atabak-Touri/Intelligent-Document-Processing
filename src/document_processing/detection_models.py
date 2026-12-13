from enum import Enum
from pydantic import BaseModel, Field


class DataCategory(str, Enum):
    PERSONAL_DATA = "PERSONAL_DATA"
    BUSINESS_CONFIDENTIAL = "BUSINESS_CONFIDENTIAL"
    REVIEW_REQUIRED = "REVIEW_REQUIRED"


class DetectionResult(BaseModel):
    entity_type: str
    category: DataCategory

    value: str

    start: int = Field(ge=0)
    end: int = Field(gt=0)

    score: float = Field(ge=0.0, le=1.0)

    source: str
    language: str