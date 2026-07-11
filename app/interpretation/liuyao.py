"""Liuyao interpretation module."""

from typing import Dict, Optional
from app.interpretation.base import BaseInterpreter
from app.engines.liuyao import LiuyaoReading


class LiuyaoInterpreter(BaseInterpreter):
    """Interpreter for Liuyao (Six Lines) readings."""

    HEXAGRAM_KEYWORDS = {
        1: "Creation, beginnings, strong action",
        2: "Receptivity, yielding, nurturing",
        3: "Difficulty, chaos, newness",
        4: "Youthful folly, inexperience",
        5: "Waiting, patience, timing",
        # ... (would continue for all 64 hexagrams)
    }

    def _load_templates(self) -> None:
        """Load Liuyao interpretation templates."""
        self.templates = {
            "intro": "I Ching (Liuyao) Analysis",
            "present": "Present Situation",
            "changing": "Changing Lines",
            "future": "Future Tendency",
        }

    def interpret(self, reading: LiuyaoReading) -> str:
        """Interpret a Liuyao reading.
        
        Args:
            reading: LiuyaoReading object
            
        Returns:
            Interpretation text
        """
        lines = []
        
        # Header
        lines.append("# I Ching Reading (六爻 - Liuyao)\n")
        lines.append(f"**Reading Time**: {reading.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"**Method**: {reading.method}\n")
        
        if reading.question:
            lines.append(f"**Question**: {reading.question}\n")
        
        # Present situation
        lines.append("## Present Situation")
        hex_info = reading.present_hexagram
        lines.append(f"**Hexagram #{hex_info.hexagram_number}: {hex_info.hexagram_name}**\n")
        lines.append(f"Trigrams: {hex_info.lower_trigram} (lower) / {hex_info.upper_trigram} (upper)\n")
        
        # Line breakdown
        lines.append("### Six Lines (from bottom to top)")
        for line in hex_info.lines:
            line_type = "Yang (Solid)" if "Yang" in line.line_type.value else "Yin (Broken)"
            lines.append(f"  **{line.hexagram_position}**: {line_type}")
        lines.append()
        
        # Changing lines
        if reading.changing_lines:
            lines.append(f"## Changing Lines")
            lines.append(f"Lines changing at positions: {', '.join(map(str, reading.changing_lines))}\n")
            
            if reading.future_hexagram:
                lines.append("## Future Tendency (Transformation)")
                fut_hex = reading.future_hexagram
                lines.append(f"**Hexagram #{fut_hex.hexagram_number}: {fut_hex.hexagram_name}**\n")
                lines.append(f"The changing lines transform the situation toward this new state.\n")
        else:
            lines.append(self.add_recommendation(
                "No changing lines indicate a stable situation. The present hexagram fully describes your situation."
            ))
        
        # Interpretation
        lines.append("## Overall Interpretation")
        lines.append(
            "Consider how the primary hexagram and any transformations relate to your question. "
            "Changing lines indicate dynamic movement and evolution of the situation.\n"
        )
        
        return "".join(lines)
