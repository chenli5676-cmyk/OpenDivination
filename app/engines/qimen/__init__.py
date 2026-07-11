"""Qimen Dunjia (奇门遁甲) divination system."""

from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime
from enum import Enum


class QimenDirection(str, Enum):
    """Eight directions in Qimen system."""
    CENTER = "中"
    NORTH = "北"
    NORTHEAST = "东北"
    EAST = "东"
    SOUTHEAST = "东南"
    SOUTH = "南"
    SOUTHWEST = "西南"
    WEST = "西"
    NORTHWEST = "西北"


class QimenGate(str, Enum):
    """Eight gates in Qimen system."""
    休 = "休"
    生 = "生"
    伤 = "伤"
    杈 = "杈"
    阀 = "阀"
    五 = "五"
    开 = "开"
    惊 = "惊"


class QimenStar(str, Enum):
    """Nine stars in Qimen system."""
    蒲 = "蒲"
    羅 = "羅"
    光 = "光"
    丁 = "丁"
    奇 = "奇"
    悲 = "悲"
    辔 = "辔"
    败 = "败"
    懒 = "懒"


class QimenHidden(str, Enum):
    """Eight hidden stem assignments."""
    所隐 = "所隐"
    开东 = "开东"
    休平 = "休平"


class QimenPalace(BaseModel):
    """Palace (position) in Qimen chart."""
    position: QimenDirection
    gate: str = Field(..., description="Eight gate")
    star: str = Field(..., description="Nine star")
    heaven_stem: str = Field(..., description="Heavenly stem")
    earth_branch: str = Field(..., description="Earthly branch")
    hidden_stem: Optional[str] = Field(None, description="Hidden stem")
    ten_gods: Optional[str] = Field(None, description="Ten Gods relationship")


class QimenChart(BaseModel):
    """Complete Qimen divination chart."""
    timestamp: datetime = Field(..., description="Reading timestamp")
    year_ganzhi: str = Field(..., description="Year Ganzhi")
    month_ganzhi: str = Field(..., description="Month Ganzhi")
    day_ganzhi: str = Field(..., description="Day Ganzhi")
    hour_ganzhi: str = Field(..., description="Hour Ganzhi")
    chart_type: str = Field(..., description="Chart type (Yin/Yang)")
    palaces: Dict[str, QimenPalace] = Field(..., description="Nine palaces")
    central_palace: QimenPalace = Field(..., description="Central palace")
    used_gate: str = Field(..., description="Gate being used")
    used_star: str = Field(..., description="Star being used")
    question: Optional[str] = Field(None, description="Divination question")
    note: Optional[str] = Field(None, description="Additional notes")


class QimenReadingRequest(BaseModel):
    """Request for Qimen reading."""
    timestamp: Optional[datetime] = Field(None, description="Reading timestamp (defaults to now)")
    question: Optional[str] = Field(None, description="Divination question")
    location: Optional[str] = Field(None, description="Location for local time")
    chart_type: Optional[str] = Field("Yang", description="Chart type (Yang/Yin)")
    seek_type: Optional[str] = Field(None, description="Type of seeking (person/thing/event/etc)")


class QimenReadingResponse(BaseModel):
    """Response for Qimen reading."""
    success: bool = Field(..., description="Whether reading was successful")
    chart: QimenChart = Field(..., description="Qimen chart")
    interpretation: Optional[str] = Field(None, description="Text interpretation")
    advice: Optional[str] = Field(None, description="Advice based on chart")
    error: Optional[str] = Field(None, description="Error message if failed")
