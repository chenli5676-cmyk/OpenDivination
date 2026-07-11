"""Liuyao divination engine."""

from datetime import datetime
from typing import List, Tuple
from app.core.randomizer import Randomizer
from app.core.hexagram import HexagramSystem
from app.engines.liuyao import (
    LiuyaoLine,
    LiuyaoLineType,
    LiuyaoHexagram,
    LiuyaoReading,
    LiuyaoReadingRequest,
    LiuyaoReadingResponse,
)


class LiuyaoEngine:
    """Liuyao (六爻) divination engine.
    
    Liuyao is a method of consulting the I Ching using six lines.
    Each line can be static (yin/yang) or changing (yin moving/yang moving).
    Changing lines transform the present hexagram into a future hexagram.
    """

    def __init__(self):
        """Initialize Liuyao engine."""
        self.randomizer = Randomizer()
        self.hexagram_sys = HexagramSystem()

    def _generate_line_coin_method(self) -> Tuple[LiuyaoLineType, bool]:
        """Generate a line using coin method.
        
        Three coins, each heads=1, tails=2:
        - 3 = 1+1+1 = yang static (阳)
        - 4 = 2+1+1 = yin static (阴)
        - 5 = 1+1+2 = yang changing (阳动)
        - 6 = 2+2+2 = yin changing (阴动)
        
        Returns:
            Tuple of (line_type, is_changing)
        """
        coins = self.randomizer.dice(sides=2, rolls=3)
        total = sum(coins)

        if total == 3:
            return LiuyaoLineType.YANG_STATIC, False
        elif total == 4:
            return LiuyaoLineType.YIN_STATIC, False
        elif total == 5:
            return LiuyaoLineType.YANG_CHANGING, True
        else:  # total == 6
            return LiuyaoLineType.YIN_CHANGING, True

    def _generate_line_yarrow_method(self) -> Tuple[LiuyaoLineType, bool]:
        """Generate a line using yarrow stalk method.
        
        More complex method with 16 possible counts.
        Simplified version for this implementation.
        
        Returns:
            Tuple of (line_type, is_changing)
        """
        # Simplified: random between 0-15
        result = self.randomizer.randint(0, 15)

        if result <= 3:
            return LiuyaoLineType.YANG_STATIC, False
        elif result <= 7:
            return LiuyaoLineType.YIN_STATIC, False
        elif result <= 11:
            return LiuyaoLineType.YANG_CHANGING, True
        else:
            return LiuyaoLineType.YIN_CHANGING, True

    def _generate_six_lines(self, method: str = "coin") -> Tuple[List[LiuyaoLineType], List[int]]:
        """Generate six lines for hexagram.
        
        Args:
            method: "coin" or "yarrow"
            
        Returns:
            Tuple of (lines_list, changing_positions)
        """
        lines = []
        changing_positions = []

        for pos in range(6):
            if method == "yarrow":
                line_type, is_changing = self._generate_line_yarrow_method()
            else:
                line_type, is_changing = self._generate_line_coin_method()

            lines.append(line_type)
            if is_changing:
                changing_positions.append(pos + 1)

        return lines, changing_positions

    def _lines_to_hexagram_number(self, lines: List[LiuyaoLineType]) -> int:
        """Convert lines to hexagram number.
        
        Args:
            lines: List of 6 line types (bottom to top)
            
        Returns:
            Hexagram number (1-64)
        """
        # Convert to binary string (from bottom to top)
        binary_str = ""
        for line in lines:
            if "阳" in line.value:
                binary_str = "1" + binary_str
            else:
                binary_str = "0" + binary_str

        # Convert to decimal
        hex_index = int(binary_str, 2)
        return hex_index + 1

    def _get_position_name(self, position: int) -> str:
        """Get name of line position.
        
        Args:
            position: Position 1-6 from bottom
            
        Returns:
            Position name
        """
        names = ["初", "二", "三", "四", "五", "上"]
        return names[position - 1] if 1 <= position <= 6 else "未知"

    def generate_reading(self, request: LiuyaoReadingRequest) -> LiuyaoReadingResponse:
        """Generate a Liuyao divination reading.
        
        Args:
            request: LiuyaoReadingRequest
            
        Returns:
            LiuyaoReadingResponse
        """
        try:
            # Generate six lines
            lines, changing_positions = self._generate_six_lines(request.method)

            # Get hexagram number
            hex_number = self._lines_to_hexagram_number(lines)
            hex_info = self.hexagram_sys.get_hexagram_by_number(hex_number)

            if not hex_info:
                raise ValueError(f"Invalid hexagram number: {hex_number}")

            # Create line objects
            line_objects = []
            for pos in range(1, 7):
                line_type = lines[pos - 1]
                line_obj = LiuyaoLine(
                    position=pos,
                    line_type=line_type,
                    hexagram_position=self._get_position_name(pos),
                )
                line_objects.append(line_obj)

            # Create present hexagram
            present_hex = LiuyaoHexagram(
                lower_trigram=hex_info["lower_trigram"],
                upper_trigram=hex_info["upper_trigram"],
                hexagram_number=hex_number,
                hexagram_name=hex_info.get("name", f"Hexagram {hex_number}"),
                lines=line_objects,
            )

            # Generate future hexagram if there are changing lines
            future_hex = None
            if changing_positions:
                future_hex_idx = self.hexagram_sys.get_changing_lines_hexagram(
                    hex_number - 1, changing_positions
                )
                future_hex_info = self.hexagram_sys.get_hexagram_by_index(future_hex_idx)
                if future_hex_info:
                    future_lines = []
                    for pos in range(1, 7):
                        future_line_type = "阳" if lines[pos - 1] == LiuyaoLineType.YANG_CHANGING else "阴"
                        future_line_obj = LiuyaoLine(
                            position=pos,
                            line_type=LiuyaoLineType.YANG_STATIC if "阳" in future_line_type else LiuyaoLineType.YIN_STATIC,
                            hexagram_position=self._get_position_name(pos),
                        )
                        future_lines.append(future_line_obj)

                    future_hex = LiuyaoHexagram(
                        lower_trigram=future_hex_info["lower_trigram"],
                        upper_trigram=future_hex_info["upper_trigram"],
                        hexagram_number=future_hex_info["number"],
                        hexagram_name=future_hex_info.get("name", f"Hexagram {future_hex_info['number']}"),
                        lines=future_lines,
                    )

            # Create reading
            reading = LiuyaoReading(
                timestamp=request.timestamp or datetime.now(),
                present_hexagram=present_hex,
                changing_lines=changing_positions,
                future_hexagram=future_hex,
                question=request.question,
                method=request.method,
            )

            # Generate interpretation
            interpretation = self._generate_interpretation(reading, request)

            return LiuyaoReadingResponse(
                success=True,
                reading=reading,
                interpretation=interpretation,
            )

        except Exception as e:
            return LiuyaoReadingResponse(
                success=False,
                error=str(e),
            )

    def _generate_interpretation(self, reading: LiuyaoReading, request: LiuyaoReadingRequest) -> str:
        """Generate interpretation of reading.
        
        Args:
            reading: LiuyaoReading
            request: LiuyaoReadingRequest
            
        Returns:
            Interpretation text
        """
        lines = []
        lines.append(f"Liuyao Reading - {reading.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"Method: {reading.method}")
        
        if request.question:
            lines.append(f"Question: {request.question}")
        
        lines.append(f"\nPresent Situation: {reading.present_hexagram.hexagram_name}")
        lines.append(f"Hexagram #{reading.present_hexagram.hexagram_number}")
        
        if reading.changing_lines:
            lines.append(f"\nChanging lines at positions: {', '.join(map(str, reading.changing_lines))}")
            if reading.future_hexagram:
                lines.append(f"Transformation: {reading.future_hexagram.hexagram_name}")
                lines.append(f"Future Hexagram #{reading.future_hexagram.hexagram_number}")
        else:
            lines.append("\nNo changing lines - situation is stable.")
        
        return "\n".join(lines)
