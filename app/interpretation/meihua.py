"""Meihua interpretation module."""

from app.interpretation.base import BaseInterpreter
from app.engines.meihua import MeihuaReading


class MeihuaInterpreter(BaseInterpreter):
    """Interpreter for Meihua Yishu readings."""

    def _load_templates(self) -> None:
        """Load Meihua interpretation templates."""
        self.templates = {
            "intro": "Plum Blossom Divination Analysis",
            "hexagram": "Hexagram Analysis",
            "transformation": "Transformation",
        }

    def interpret(self, reading: MeihuaReading) -> str:
        """Interpret a Meihua reading.
        
        Args:
            reading: MeihuaReading object
            
        Returns:
            Interpretation text
        """
        lines = []
        
        # Header
        lines.append("# Meihua Yishu (梅花易数) Reading\n")
        lines.append(f"**Reading Time**: {reading.timestamp.strftime('%Y-%m-%d %H:%M')}\n")
        
        if reading.subject:
            lines.append(f"**Subject**: {reading.subject}\n")
        
        # Hexagram information
        lines.append("## Current Hexagram")
        lines.append(f"**Hexagram #{reading.hexagram_number}**\n")
        lines.append(f"Trigrams: {reading.hexagram_lower} (lower) / {reading.hexagram_upper} (upper)\n")
        
        # Changing line
        if reading.changing_line:
            lines.append(f"## Moving Line")
            lines.append(f"Line at position {reading.changing_line} is moving.\n")
            
            if reading.transformed_hexagram:
                lines.append(f"## Transformation")
                lines.append(f"This transforms into Hexagram #{reading.transformed_hexagram}\n")
                lines.append(
                    "The moving line indicates the situation's tendency to evolve. "
                    "Observe the transformation hexagram for the emerging situation.\n"
                )
        
        # Interpretation
        lines.append("## Interpretation")
        lines.append(
            "Meihua provides a clear, direct answer to your inquiry. "
            "The hexagram and any transformations guide your understanding of the situation.\n"
        )
        
        if reading.interpretation:
            lines.append(reading.interpretation)
        
        if reading.advice:
            lines.append(self.add_recommendation(reading.advice))
        
        return "".join(lines)
