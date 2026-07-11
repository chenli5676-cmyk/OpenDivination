"""Meihua Yishu engine implementation."""

from datetime import datetime
from typing import Tuple, Optional
from app.core.ganzhi import GanzhiSystem
from app.core.calendar import CalendarSystem
from app.core.randomizer import Randomizer
from app.core.hexagram import HexagramSystem
from app.engines.meihua import (
    MeihuaReading,
    MeihuaReadingRequest,
    MeihuaReadingResponse,
)


class MeihuaEngine:
    """Meihua Yishu (梅花易数) divination engine.
    
    Meihua Yishu is a simplified and more accessible form of I Ching divination.
    It determines hexagrams based on time, numbers, or symbols.
    """

    def __init__(self):
        """Initialize Meihua engine."""
        self.ganzhi = GanzhiSystem()
        self.calendar = CalendarSystem()
        self.randomizer = Randomizer()
        self.hexagram_sys = HexagramSystem()

    def _get_hexagram_from_time(self, timestamp: datetime) -> Tuple[int, Optional[int]]:
        """Get hexagram from time using Meihua method.
        
        Method: (year number + month number + day number + hour number) mod 8 for upper trigram,
        similar calculation for lower trigram.
        
        Args:
            timestamp: Timestamp for calculation
            
        Returns:
            Tuple of (hexagram_number, changing_line) or (None, None) on error
        """
        try:
            year_num = timestamp.year % 10
            month_num = timestamp.month
            day_num = timestamp.day % 10
            hour_num = (timestamp.hour + 1) // 2 + 1  # Convert to double hour (1-12)

            # Calculate upper and lower trigram indices
            upper_sum = (year_num + month_num + day_num + hour_num) % 8
            lower_sum = (year_num * 2 + month_num + day_num + hour_num) % 8

            # Hexagram index
            hexagram_idx = upper_sum * 8 + lower_sum
            hexagram_num = hexagram_idx + 1

            # Determine changing line
            changing_line = (year_num + month_num + day_num + hour_num) % 6 + 1

            return hexagram_num, changing_line

        except Exception as e:
            return None, None

    def _get_hexagram_from_number(self, number: int) -> Tuple[int, Optional[int]]:
        """Get hexagram from a number.
        
        Args:
            number: Input number
            
        Returns:
            Tuple of (hexagram_number, changing_line)
        """
        hexagram_num = (number % 64) + 1
        changing_line = (number % 6) + 1
        return hexagram_num, changing_line

    def _get_hexagram_info(self, hexagram_num: int) -> Tuple[str, str, int]:
        """Get hexagram information.
        
        Args:
            hexagram_num: Hexagram number (1-64)
            
        Returns:
            Tuple of (upper_trigram, lower_trigram, hexagram_number)
        """
        hex_info = self.hexagram_sys.get_hexagram_by_number(hexagram_num)
        if hex_info:
            return (
                hex_info["upper_trigram"],
                hex_info["lower_trigram"],
                hex_info["number"],
            )
        return None, None, None

    def generate_reading(self, request: MeihuaReadingRequest) -> MeihuaReadingResponse:
        """Generate a Meihua divination reading.
        
        Args:
            request: MeihuaReadingRequest
            
        Returns:
            MeihuaReadingResponse
        """
        try:
            timestamp = request.timestamp or datetime.now()

            # Determine hexagram based on method
            if request.method == "time":
                hexagram_num, changing_line = self._get_hexagram_from_time(timestamp)
            elif request.method == "number" and request.number is not None:
                hexagram_num, changing_line = self._get_hexagram_from_number(request.number)
            else:
                # Default to time method
                hexagram_num, changing_line = self._get_hexagram_from_time(timestamp)

            if hexagram_num is None:
                raise ValueError("Unable to determine hexagram")

            # Get hexagram information
            upper_tri, lower_tri, hex_num = self._get_hexagram_info(hexagram_num)

            if upper_tri is None:
                raise ValueError(f"Invalid hexagram number: {hexagram_num}")

            # Calculate transformed hexagram if there's a changing line
            transformed_hex_num = None
            if changing_line:
                try:
                    transformed_idx = self.hexagram_sys.get_changing_lines_hexagram(
                        hexagram_num - 1, [changing_line]
                    )
                    transformed_hex_info = self.hexagram_sys.get_hexagram_by_index(transformed_idx)
                    if transformed_hex_info:
                        transformed_hex_num = transformed_hex_info["number"]
                except:
                    pass

            # Create reading
            reading = MeihuaReading(
                timestamp=timestamp,
                subject=request.subject,
                hexagram_upper=upper_tri,
                hexagram_lower=lower_tri,
                hexagram_number=hex_num,
                changing_line=changing_line,
                transformed_hexagram=transformed_hex_num,
            )

            # Generate interpretation
            interpretation = self._generate_interpretation(reading)
            reading.interpretation = interpretation

            # Generate advice
            advice = self._generate_advice(reading)
            reading.advice = advice

            return MeihuaReadingResponse(
                success=True,
                reading=reading,
            )

        except Exception as e:
            return MeihuaReadingResponse(
                success=False,
                error=str(e),
            )

    def _generate_interpretation(self, reading: MeihuaReading) -> str:
        """Generate interpretation of reading.
        
        Args:
            reading: MeihuaReading
            
        Returns:
            Interpretation text
        """
        lines = []
        lines.append(f"Meihua Reading - {reading.timestamp.strftime('%Y-%m-%d %H:%M')}")
        
        if reading.subject:
            lines.append(f"Subject: {reading.subject}")
        
        lines.append(f"Hexagram: {reading.hexagram_number}")
        lines.append(f"Trigrams: {reading.hexagram_lower} (lower) / {reading.hexagram_upper} (upper)")
        
        if reading.changing_line:
            lines.append(f"Changing Line: Position {reading.changing_line}")
            if reading.transformed_hexagram:
                lines.append(f"Transformation to Hexagram: {reading.transformed_hexagram}")
        
        return "\n".join(lines)

    def _generate_advice(self, reading: MeihuaReading) -> str:
        """Generate advice based on reading.
        
        Args:
            reading: MeihuaReading
            
        Returns:
            Advice text
        """
        advices = [
            "Reflect on the hexagram's meaning.",
            "Consider both current situation and potential transformation.",
            "Act in harmony with the natural flow indicated by the reading.",
        ]
        return " ".join(advices)
