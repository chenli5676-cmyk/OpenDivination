"""Astro Dice divination system."""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class AstroDiceResult(BaseModel):
    """Result from Astro Dice roll."""
    timestamp: datetime = Field(..., description="Roll timestamp")
    rolls: List[int] = Field(..., description="Individual die results")
    positions: List[str] = Field(..., description="Astrological positions")
    interpretation: Optional[str] = Field(None, description="Interpretation")
    question: Optional[str] = Field(None, description="Question asked")


class AstroDiceReadingRequest(BaseModel):
    """Request for Astro Dice reading."""
    question: Optional[str] = Field(None, description="Question for reading")
    num_dice: int = Field(default=3, ge=1, le=5, description="Number of dice to roll")
    timestamp: Optional[datetime] = Field(None, description="Reading timestamp")


class AstroDiceReadingResponse(BaseModel):
    """Response for Astro Dice reading."""
    success: bool = Field(..., description="Whether reading was successful")
    result: Optional[AstroDiceResult] = Field(None, description="Astro Dice result")
    error: Optional[str] = Field(None, description="Error message if failed")
