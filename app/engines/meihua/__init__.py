"""Meihua Yishu (Plum Blossom Divination) system."""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class MeihuaReading(BaseModel):
    """Meihua divination reading."""
    timestamp: datetime = Field(..., description="Reading timestamp")
    subject: Optional[str] = Field(None, description="Subject of inquiry")
    hexagram_upper: str = Field(..., description="Upper trigram")
    hexagram_lower: str = Field(..., description="Lower trigram")
    hexagram_number: int = Field(..., ge=1, le=64, description="I Ching hexagram number")
    changing_line: Optional[int] = Field(None, ge=1, le=6, description="Position of changing line")
    transformed_hexagram: Optional[int] = Field(None, description="Hexagram after transformation")
    interpretation: Optional[str] = Field(None, description="Interpretation")
    advice: Optional[str] = Field(None, description="Advice")


class MeihuaReadingRequest(BaseModel):
    """Request for Meihua reading."""
    subject: Optional[str] = Field(None, description="Subject of inquiry")
    method: str = Field(default="time", description="Method: 'time', 'number', 'symbol'")
    timestamp: Optional[datetime] = Field(None, description="Reading timestamp")
    number: Optional[int] = Field(None, description="Number for number method")


class MeihuaReadingResponse(BaseModel):
    """Response for Meihua reading."""
    success: bool = Field(..., description="Whether reading was successful")
    reading: Optional[MeihuaReading] = Field(None, description="Meihua reading")
    error: Optional[str] = Field(None, description="Error message if failed")
