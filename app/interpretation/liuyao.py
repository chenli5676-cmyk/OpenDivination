"""Liuyao interpretation module."""

from typing import Dict, Any, List
from app.interpretation.base import BaseInterpreter, InterpretationRequest, InterpretationResponse


class LiuyaoInterpreter(BaseInterpreter):
    """Interpreter for Liuyao (Six Line) readings."""

    # Hexagram meanings (simplified - only first few)
    HEXAGRAM_MEANINGS = {
        1: {"name": "乾乾", "meaning": "Pure creation, strong action, beginnings"},
        2: {"name": "坤坤", "meaning": "Receptivity, yielding, foundations"},
        3: {"name": "屯屯", "meaning": "Difficulty at beginning, chaos, potential"},
        4: {"name": "蒙蒙", "meaning": "Youthful folly, inexperience, learning"},
        5: {"name": "需需", "meaning": "Waiting, patience, timing"},
        6: {"name": "試試", "meaning": "Conflict, opposition, tension"},
    }

    # Line position meanings
    LINE_POSITIONS = {
        1: "Foundation, beginning, initial conditions",
        2: "Development, early stage, establishment",
        3: "Transition, critical point, change",
        4: "Peak, plateau, consolidation",
        5: "Decline, waning influence, ending",
        6: "Conclusion, completion, new beginning",
    }

    def __init__(self):
        """Initialize Liuyao interpreter."""
        super().__init__()
        self.hexagram_meanings = self.HEXAGRAM_MEANINGS
        self.line_positions = self.LINE_POSITIONS

    def interpret(self, request: InterpretationRequest) -> InterpretationResponse:
        """Generate Liuyao interpretation.
        
        Args:
            request: InterpretationRequest containing reading data
            
        Returns:
            InterpretationResponse
        """
        context = request.context
        detail_level = request.detail_level

        # Extract key information
        present_hex_num = context.get("present_hexagram_number", 0)
        future_hex_num = context.get("future_hexagram_number")
        changing_lines = context.get("changing_lines", [])

        # Generate interpretation
        if detail_level == "brief":
            summary = self._get_brief_interpretation(context)
        elif detail_level == "detailed":
            summary = self._get_detailed_interpretation(context)
        else:
            summary = self._get_medium_interpretation(context)

        # Extract keywords
        keywords = self._extract_keywords(context)

        # Generate advice
        advice = self._generate_advice(context)

        return InterpretationResponse(
            summary=summary,
            keywords=keywords,
            advice=advice,
        )

    def _get_brief_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate brief Liuyao interpretation."""
        present_hex_num = context.get("present_hexagram_number", 0)
        hex_info = self.hexagram_meanings.get(present_hex_num, {})

        return f"Hexagram {present_hex_num}: {hex_info.get('meaning', 'Unknown')}"

    def _get_medium_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate medium-level Liuyao interpretation."""
        present_hex_num = context.get("present_hexagram_number", 0)
        future_hex_num = context.get("future_hexagram_number")
        changing_lines = context.get("changing_lines", [])

        hex_info = self.hexagram_meanings.get(present_hex_num, {})

        lines = [
            f"Present Situation - Hexagram {present_hex_num}: {hex_info.get('meaning', 'Unknown')}",
        ]

        if changing_lines:
            lines.append(f"\nChanging Lines (positions): {', '.join(map(str, changing_lines))}")
            for line_pos in changing_lines:
                if 1 <= line_pos <= 6:
                    lines.append(f"  Line {line_pos}: {self.line_positions[line_pos]}")

        if future_hex_num:
            future_info = self.hexagram_meanings.get(future_hex_num, {})
            lines.append(f"\nFuture Development - Hexagram {future_hex_num}: {future_info.get('meaning', 'Unknown')}")        
        return "\n".join(lines)

    def _get_detailed_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate detailed Liuyao interpretation."""
        return self._get_medium_interpretation(context) + "\n\nDetailed line analysis..."

    def _extract_keywords(self, context: Dict[str, Any]) -> List[str]:
        """Extract keywords from Liuyao reading."""
        present_hex_num = context.get("present_hexagram_number", 0)
        hex_info = self.hexagram_meanings.get(present_hex_num, {})
        changing_lines = context.get("changing_lines", [])

        keywords = [hex_info.get("name", f"Hex {present_hex_num}")]

        if changing_lines:
            keywords.append("transformation")
            keywords.append("change")

        return keywords

    def _generate_advice(self, context: Dict[str, Any]) -> str:
        """Generate Liuyao advice."""
        changing_lines = context.get("changing_lines", [])

        if changing_lines:
            return "The changing lines indicate transformation ahead. Be prepared for evolution in your situation."
        else:
            return "The hexagram shows a stable situation. Continue your current course with awareness."
