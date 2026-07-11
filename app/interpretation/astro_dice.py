"""Astro Dice interpretation module."""

from app.interpretation.base import BaseInterpreter
from app.engines.astro_dice import AstroDiceResult


class AstroDiceInterpreter(BaseInterpreter):
    """Interpreter for Astro Dice readings."""

    PLANETARY_THEMES = {
        "Sun": "Core identity and will",
        "Moon": "Emotional and instinctive nature",
        "Mercury": "Communication and intellect",
        "Venus": "Values and relationships",
        "Mars": "Action and assertiveness",
        "Jupiter": "Growth and expansion",
        "Saturn": "Limits and responsibilities",
        "Uranus": "Innovation and disruption",
        "Neptune": "Dreams and spirituality",
        "Pluto": "Transformation and power",
        "Chiron": "Healing and integration",
        "Moon's Node": "Destiny and purpose",
    }

    def _load_templates(self) -> None:
        """Load Astro Dice interpretation templates."""
        self.templates = {
            "intro": "Astrological Dice Reading",
            "planets": "Planetary Influences",
        }

    def interpret(self, result: AstroDiceResult) -> str:
        """Interpret an Astro Dice result.
        
        Args:
            result: AstroDiceResult object
            
        Returns:
            Interpretation text
        """
        lines = []
        
        # Header
        lines.append("# Astro Dice Reading\n")
        lines.append(f"**Reading Time**: {result.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"**Dice Rolled**: {len(result.rolls)}\n")
        
        if result.question:
            lines.append(f"**Question**: {result.question}\n")
        
        # Planetary positions
        lines.append("## Astrological Positions\n")
        
        for i, (position, roll) in enumerate(zip(result.positions, result.rolls)):
            theme = self.PLANETARY_THEMES.get(position, "Unknown energy")
            lines.append(f"**{i + 1}. {position}** (Roll: {roll})")
            lines.append(f"   {theme}\n")
        
        # Planetary interactions
        lines.append("## Reading Interpretation")
        lines.append(self._generate_planetary_reading(result))
        
        # Guidance
        lines.append("## Guidance\n")
        lines.append(
            "These planetary energies show which astrological forces are most influential in your situation. "
            "Consider how to work with these energies constructively. "
            "Harmony comes from balancing different planetary qualities.\n"
        )
        
        return "".join(lines)
    
    def _generate_planetary_reading(self, result: AstroDiceResult) -> str:
        """Generate a combined planetary reading.
        
        Args:
            result: AstroDiceResult
            
        Returns:
            Generated reading text
        """
        if len(result.positions) == 1:
            pos = result.positions[0]
            theme = self.PLANETARY_THEMES.get(pos, "this energy")
            return f"\nThe dominant energy is {pos}. Focus on {theme}.\n"
        
        elif len(result.positions) == 2:
            pos1, pos2 = result.positions[0], result.positions[1]
            return f"\n{pos1} and {pos2} energies interact in your situation. " \
                   f"Consider how these planetary forces work together.\n"
        
        else:
            return f"\nYou have {len(result.positions)} planetary influences active. " \
                   f"This indicates a complex, multifaceted situation requiring balance.\n"
