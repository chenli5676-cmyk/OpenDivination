"""Liuyao (Six Lines) divination system."""

from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime
from enum import Enum


class LiuyaoLineType(str, Enum):
    """Type of a line in Liuyao."""
    YANG_STATIC = "阳"
    YIN_STATIC = "阴"
    YANG_CHANGING = "阳动"
    YIN_CHANGING = "阴动"


class LiuyaoLine(BaseModel):
    """A single line in Liuyao reading."""
    position: int = Field(..., ge=1, le=6, description="Line position (1=bottom, 6=top)")
    line_type: LiuyaoLineType
    hexagram_position: str = Field(..., description="Position in hexagram (初/二/三/四/五/上)")
    interpretation: Optional[str] = Field(None, description="Line interpretation")


class LiuyaoHexagram(BaseModel):
    """A hexagram in Liuyao system."""
    lower_trigram: str = Field(..., description="Lower trigram")
    upper_trigram: str = Field(..., description="Upper trigram")
    hexagram_number: int = Field(..., ge=1, le=64, description="I Ching hexagram number")
    hexagram_name: str = Field(..., description="Hexagram name")
    lines: List[LiuyaoLine] = Field(..., description="Six lines")


class LiuyaoReading(BaseModel):
    """Complete Liuyao divination reading."""
    timestamp: datetime = Field(..., description="Reading timestamp")
    present_hexagram: LiuyaoHexagram = Field(..., description="Present situation hexagram")
    changing_lines: List[int] = Field(default=[], description="Positions of changing lines")
    future_hexagram: Optional[LiuyaoHexagram] = Field(None, description="Future hexagram after transformation")
    question: Optional[str] = Field(None, description="Divination question")
    method: str = Field(default="yarrow", description="Method used (yarrow/coin)")


class LiuyaoReadingRequest(BaseModel):
    """Request for Liuyao reading."""
    question: Optional[str] = Field(None, description="Divination question")
    method: str = Field(default="coin", description="Method: 'yarrow' or 'coin'")
    timestamp: Optional[datetime] = Field(None, description="Reading timestamp")


class LiuyaoReadingResponse(BaseModel):
    """Response for Liuyao reading."""
    success: bool = Field(..., description="Whether reading was successful")
    reading: Optional[LiuyaoReading] = Field(None, description="Liuyao reading")
    interpretation: Optional[str] = Field(None, description="Text interpretation")
    error: Optional[str] = Field(None, description="Error message if failed")
