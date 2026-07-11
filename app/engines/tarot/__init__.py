"""Tarot reading system."""

from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime
from enum import Enum


class TarotOrientation(str, Enum):
    """Card orientation."""
    UPRIGHT = "Upright"
    REVERSED = "Reversed"


class TarotSpreadType(str, Enum):
    """Common tarot spreads."""
    SINGLE_CARD = "single"
    THREE_CARD = "three"
    CELTIC_CROSS = "celtic_cross"
    PAST_PRESENT_FUTURE = "ppf"


class TarotCard(BaseModel):
    """A single tarot card."""
    name: str = Field(..., description="Card name")
    number: int = Field(..., ge=0, le=77, description="Card number (0-77)")
    arcana_type: str = Field(..., description="Major or Minor Arcana")
    suit: Optional[str] = Field(None, description="Suit (Cups, Wands, Swords, Pentacles)")
    meaning_upright: str = Field(..., description="Meaning when upright")
    meaning_reversed: str = Field(..., description="Meaning when reversed")
    orientation: TarotOrientation
    position_meaning: Optional[str] = Field(None, description="Meaning in spread position")


class TarotPosition(BaseModel):
    """Position in a tarot spread."""
    position_number: int = Field(..., description="Position in spread")
    position_name: str = Field(..., description="Name of position")
    card: TarotCard
    interpretation: Optional[str] = Field(None, description="Interpretation for this position")


class TarotSpread(BaseModel):
    """A complete tarot spread."""
    spread_type: TarotSpreadType
    spread_name: str = Field(..., description="Human-readable spread name")
    positions: List[TarotPosition] = Field(..., description="Positions and cards")
    timestamp: datetime = Field(..., description="Reading timestamp")
    question: Optional[str] = Field(None, description="Question asked")


class TarotReadingRequest(BaseModel):
    """Request for tarot reading."""
    spread_type: TarotSpreadType = Field(default=TarotSpreadType.THREE_CARD)
    question: Optional[str] = Field(None, description="Question for reading")
    deck_type: str = Field(default="standard", description="Deck type")
    timestamp: Optional[datetime] = Field(None, description="Reading timestamp")


class TarotReadingResponse(BaseModel):
    """Response for tarot reading."""
    success: bool = Field(..., description="Whether reading was successful")
    spread: Optional[TarotSpread] = Field(None, description="Tarot spread")
    interpretation: Optional[str] = Field(None, description="Text interpretation")
    error: Optional[str] = Field(None, description="Error message if failed")
