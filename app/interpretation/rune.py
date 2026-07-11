"""Rune interpretation module."""

from app.interpretation.base import BaseInterpreter
from app.engines.rune import RuneReading


class RuneInterpreter(BaseInterpreter):
    """Interpreter for Rune readings."""

    def _load_templates(self) -> None:
        """Load Rune interpretation templates."""
        self.templates = {
            "intro": "Rune Reading Interpretation",
            "meanings": "Rune Meanings",
        }

    def interpret(self, reading: RuneReading) -> str:
        """Interpret a Rune reading.
        
        Args:
            reading: RuneReading object
            
        Returns:
            Interpretation text
        """
        lines = []
        
        # Header
        lines.append("# Rune Reading\n")
        lines.append(f"**Spread Type**: {reading.spread_type}")
        lines.append(f"**Reading Time**: {reading.timestamp.strftime('%Y-%m-%d %H:%M')}\n")
        
        if reading.question:
            lines.append(f"**Question**: {reading.question}\n")
        
        # Runes drawn
        lines.append("## Runes Drawn\n")
        
        for i, rune in enumerate(reading.runes_drawn):
            position = i + 1
            is_reversed = position in reading.reversed_positions
            orientation = "(Reversed)" if is_reversed else "(Upright)"
            
            lines.append(f"**{position}. {rune}** {orientation}\n")
        
        # Interpretation notes
        lines.append("## Interpretation")
        lines.append(
            "Runes represent natural forces and archetypal energies. "
            "Upright meanings show active, expressed energy. "
            "Reversed meanings show internalized, blocked, or inverted energy.\n"
        )
        
        # Reversed runes note
        if reading.reversed_positions:
            lines.append(f"\n**Reversed Runes**: {len(reading.reversed_positions)} of {len(reading.runes_drawn)}\n")
            lines.append(
                "Reversed runes suggest challenges, blockages, or internalized forces. "
                "They may indicate areas needing attention or transformation.\n"
            )
        
        lines.append(
            "Combined, these runes show the flow of energy in your situation and guidance for action.\n"
        )
        
        return "".join(lines)
