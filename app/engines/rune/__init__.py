"""Rune divination system."""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class RuneReading(BaseModel):
    """Rune divination reading."""
    timestamp: datetime = Field(..., description="Reading timestamp")
    runes_drawn: List[str] = Field(..., description="Rune names drawn")
    reversed_positions: List[int] = Field(default=[], description="Positions of reversed runes")
    interpretation: Optional[str] = Field(None, description="Reading interpretation")
    spread_type: str = Field(default="single", description="Type of spread")
    question: Optional[str] = Field(None, description="Question asked")


class RuneReadingRequest(BaseModel):
    """Request for Rune reading."""
    spread_type: str = Field(default="single", description="Spread type: single, three, five")
    question: Optional[str] = Field(None, description="Question for reading")
    timestamp: Optional[datetime] = Field(None, description="Reading timestamp")


class RuneReadingResponse(BaseModel):
    """Response for Rune reading."""
    success: bool = Field(..., description="Whether reading was successful")
    reading: Optional[RuneReading] = Field(None, description="Rune reading")
    error: Optional[str] = Field(None, description="Error message if failed")
