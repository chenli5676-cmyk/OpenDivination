"""Lenormand card divination system."""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class LenormandReading(BaseModel):
    """Lenormand card reading."""
    timestamp: datetime = Field(..., description="Reading timestamp")
    cards_drawn: List[str] = Field(..., description="Card names drawn")
    spread_type: str = Field(default="single", description="Spread type")
    interpretation: Optional[str] = Field(None, description="Reading interpretation")
    question: Optional[str] = Field(None, description="Question asked")


class LenormandReadingRequest(BaseModel):
    """Request for Lenormand reading."""
    spread_type: str = Field(default="single", description="Spread: single, three, grand_tableau")
    question: Optional[str] = Field(None, description="Question for reading")
    timestamp: Optional[datetime] = Field(None, description="Reading timestamp")


class LenormandReadingResponse(BaseModel):
    """Response for Lenormand reading."""
    success: bool = Field(..., description="Whether reading was successful")
    reading: Optional[LenormandReading] = Field(None, description="Lenormand reading")
    error: Optional[str] = Field(None, description="Error message if failed")
