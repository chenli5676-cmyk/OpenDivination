"""Qimen Dunjia engine implementation."""

from datetime import datetime, timedelta
from typing import Dict, Optional, Tuple
from app.core.calendar import CalendarSystem
from app.core.ganzhi import GanzhiSystem
from app.core.randomizer import Randomizer
from app.engines.qimen import (
    QimenChart,
    QimenPalace,
    QimenDirection,
    QimenReadingRequest,
    QimenReadingResponse,
)


class QimenEngine:
    """Qimen Dunjia divination engine.
    
    Qimen Dunjia (奇门遁甲) is a sophisticated divination system based on:
    - Eight directions (eight trigrams)
    - Eight gates (休生伤杈阀五开惊)
    - Nine stars (蒲羅光丁奇悲辔败懒)
    - Heavenly stems and earthly branches
    """

    # Eight gates mapping
    GATES = ["休", "生", "伤", "杈", "阀", "五", "开", "惊"]

    # Nine stars mapping
    STARS = ["蒲", "羅", "光", "丁", "奇", "悲", "辔", "败", "懒"]

    # Nine palace positions (0-8)
    POSITIONS = [
        QimenDirection.CENTER,
        QimenDirection.SOUTHEAST,
        QimenDirection.EAST,
        QimenDirection.NORTHEAST,
        QimenDirection.SOUTH,
        QimenDirection.CENTER,
        QimenDirection.NORTH,
        QimenDirection.SOUTHWEST,
        QimenDirection.WEST,
        QimenDirection.NORTHWEST,
    ]

    # Hidden stems mapping (for different charts)
    HIDDEN_STEMS_YANG = ["戊", "甲", "戊", "丙", "戊", "己", "庚", "己"]
    HIDDEN_STEMS_YIN = ["己", "乙", "己", "丁", "己", "庚", "辛", "壬"]

    def __init__(self):
        """Initialize Qimen engine."""
        self.calendar = CalendarSystem()
        self.ganzhi = GanzhiSystem()
        self.randomizer = Randomizer()

    def _get_hour_index(self, hour: int) -> int:
        """Get hour index (0-11) from hour number (0-23).
        
        Args:
            hour: Hour number (0-23)
            
        Returns:
            Hour index for Qimen (0-11)
        """
        # 23:00-01:00 (子) -> 0
        # 01:00-03:00 (丑) -> 1
        # etc.
        if hour == 23:
            return 0
        else:
            return (hour + 1) // 2

    def _calculate_palace_index(self, base_index: int, offset: int) -> int:
        """Calculate palace index with offset.
        
        Args:
            base_index: Starting palace index
            offset: Offset to apply
            
        Returns:
            New palace index (0-8)
        """
        # 9 palaces total (but center repeats)
        return (base_index + offset) % 9

    def _get_used_gate_and_star(
        self, month_index: int, day_index: int, hour_index: int, chart_type: str
    ) -> Tuple[str, str]:
        """Calculate used gate and star based on date/time.
        
        Args:
            month_index: Month index (0-11)
            day_index: Day index in month (0-29)
            hour_index: Hour index (0-11)
            chart_type: "Yang" or "Yin"
            
        Returns:
            Tuple of (gate, star)
        """
        # Simplified calculation
        gate_idx = (month_index + day_index + hour_index) % 8
        star_idx = (month_index * 2 + day_index + hour_index) % 9

        used_gate = self.GATES[gate_idx]
        used_star = self.STARS[star_idx]

        return used_gate, used_star

    def _build_chart(
        self,
        year_gz: str,
        month_gz: str,
        day_gz: str,
        hour_gz: str,
        chart_type: str,
    ) -> Dict[str, QimenPalace]:
        """Build the nine palace chart.
        
        Args:
            year_gz: Year Ganzhi
            month_gz: Month Ganzhi
            day_gz: Day Ganzhi
            hour_gz: Hour Ganzhi
            chart_type: "Yang" or "Yin"
            
        Returns:
            Dictionary of palaces
        """
        palaces = {}
        hidden_stems = self.HIDDEN_STEMS_YANG if chart_type == "Yang" else self.HIDDEN_STEMS_YIN

        # Extract branch from day ganzhi for starting position
        day_branch = day_gz[1] if len(day_gz) > 1 else "子"
        branches = [
            "子", "丑", "寅", "卯", "辰", "巳",
            "午", "未", "申", "酉", "戌", "亥"
        ]
        branch_idx = branches.index(day_branch) if day_branch in branches else 0

        # Build palaces
        for palace_idx in range(9):
            position = self.POSITIONS[palace_idx]
            gate = self.GATES[(palace_idx + branch_idx) % 8]
            star = self.STARS[(palace_idx + branch_idx) % 9]
            
            # Assign stems and branches
            heaven_stem = hour_gz[0] if len(hour_gz) > 0 else "甲"
            earth_branch = branches[(palace_idx + branch_idx) % 12]
            hidden_stem = hidden_stems[palace_idx % len(hidden_stems)]

            palace = QimenPalace(
                position=position,
                gate=gate,
                star=star,
                heaven_stem=heaven_stem,
                earth_branch=earth_branch,
                hidden_stem=hidden_stem,
            )
            palaces[str(position)] = palace

        return palaces

    def generate_reading(self, request: QimenReadingRequest) -> QimenReadingResponse:
        """Generate a Qimen divination reading.
        
        Args:
            request: QimenReadingRequest with parameters
            
        Returns:
            QimenReadingResponse with chart and interpretation
        """
        try:
            # Use current time if not specified
            timestamp = request.timestamp or datetime.now()

            # Get Ganzhi for year, month, day, hour
            from app.core.models import SolarDate
            solar_date = SolarDate(
                year=timestamp.year,
                month=timestamp.month,
                day=timestamp.day,
            )
            year_gz = self.calendar.get_year_ganzhi(timestamp.year)
            day_gz = self.calendar.get_day_ganzhi(solar_date)

            # Simplified month and hour calculation
            month_gz = f"{self.ganzhi.stems[timestamp.month % 10]}{self.ganzhi.branches[timestamp.month % 12]}"
            hour_gz = f"{self.ganzhi.stems[(timestamp.hour + 1) % 10]}{self.ganzhi.branches[self._get_hour_index(timestamp.hour)]}"

            # Determine chart type
            chart_type = request.chart_type or "Yang"

            # Calculate used gate and star
            month_idx = timestamp.month - 1
            day_idx = timestamp.day - 1
            hour_idx = self._get_hour_index(timestamp.hour)
            used_gate, used_star = self._get_used_gate_and_star(
                month_idx, day_idx, hour_idx, chart_type
            )

            # Build chart
            palaces = self._build_chart(year_gz, month_gz, day_gz, hour_gz, chart_type)

            # Get central palace
            central_palace = palaces.get(str(QimenDirection.CENTER))

            # Create chart
            chart = QimenChart(
                timestamp=timestamp,
                year_ganzhi=year_gz,
                month_ganzhi=month_gz,
                day_ganzhi=day_gz,
                hour_ganzhi=hour_gz,
                chart_type=chart_type,
                palaces=palaces,
                central_palace=central_palace,
                used_gate=used_gate,
                used_star=used_star,
                question=request.question,
            )

            # Generate interpretation
            interpretation = self._generate_interpretation(chart, request)
            advice = self._generate_advice(chart, request)

            return QimenReadingResponse(
                success=True,
                chart=chart,
                interpretation=interpretation,
                advice=advice,
            )

        except Exception as e:
            return QimenReadingResponse(
                success=False,
                chart=None,
                error=str(e),
            )

    def _generate_interpretation(self, chart: QimenChart, request: QimenReadingRequest) -> str:
        """Generate text interpretation of chart.
        
        Args:
            chart: QimenChart
            request: QimenReadingRequest
            
        Returns:
            Interpretation text
        """
        lines = []
        lines.append(f"Qimen Dunjia Reading - {chart.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"Chart Type: {chart.chart_type}")
        lines.append(f"Year: {chart.year_ganzhi} | Month: {chart.month_ganzhi} | Day: {chart.day_ganzhi} | Hour: {chart.hour_ganzhi}")
        lines.append(f"Used Gate: {chart.used_gate} | Used Star: {chart.used_star}")
        
        if request.question:
            lines.append(f"Question: {request.question}")
        
        lines.append("\nCentral Palace (Current Situation):")
        if chart.central_palace:
            cp = chart.central_palace
            lines.append(f"  Gate: {cp.gate} | Star: {cp.star} | Stem: {cp.heaven_stem}{cp.earth_branch}")
        
        return "\n".join(lines)

    def _generate_advice(self, chart: QimenChart, request: QimenReadingRequest) -> str:
        """Generate advice based on chart.
        
        Args:
            chart: QimenChart
            request: QimenReadingRequest
            
        Returns:
            Advice text
        """
        advices = []
        
        # Gate-based advice
        gate_advices = {
            "休": "This is a time for rest and recovery. Avoid major actions.",
            "生": "This is a time for growth and expansion. Good for new initiatives.",
            "伤": "This is a time of difficulty. Be cautious with major decisions.",
            "杜": "This is a time of blockage. Patience is required.",
            "闲": "This is a leisure time. Good for planning.",
            "五": "This is a balanced time. Neutral for most activities.",
            "开": "This is a time of opening. Good for breakthroughs.",
            "惊": "This is a time of surprises. Be prepared for changes.",
        }
        
        if chart.used_gate in gate_advices:
            advices.append(gate_advices[chart.used_gate])
        
        return " ".join(advices) if advices else "Proceed with awareness of current conditions."
