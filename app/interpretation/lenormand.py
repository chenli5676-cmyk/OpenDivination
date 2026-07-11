"""Lenormand interpretation module."""

from app.interpretation.base import BaseInterpreter
from app.engines.lenormand import LenormandReading


class LenormandInterpreter(BaseInterpreter):
    """Interpreter for Lenormand readings."""

    def _load_templates(self) -> None:
        """Load Lenormand interpretation templates."""
        self.templates = {
            "intro": "Lenormand Reading Interpretation",
            "narrative": "Card Narrative",
        }

    def interpret(self, reading: LenormandReading) -> str:
        """Interpret a Lenormand reading.
        
        Args:
            reading: LenormandReading object
            
        Returns:
            Interpretation text
        """
        lines = []
        
        # Header
        lines.append("# Lenormand Reading\n")
        lines.append(f"**Spread Type**: {reading.spread_type}")
        lines.append(f"**Reading Time**: {reading.timestamp.strftime('%Y-%m-%d %H:%M')}\n")
        
        if reading.question:
            lines.append(f"**Question**: {reading.question}\n")
        
        # Cards in order
        lines.append("## Cards in Order\n")
        
        for i, card in enumerate(reading.cards_drawn):
            lines.append(f"**{i + 1}. {card}**\n")
        
        # Interpretation approach
        lines.append("## Interpretation Approach")
        lines.append(
            "Lenormand cards speak directly and clearly. Read them in sequence to understand the narrative. "
            "Notice patterns, themes, and card combinations. The sequence tells a story about your situation.\n"
        )
        
        # Card relationships
        if len(reading.cards_drawn) >= 3:
            lines.append("## Card Combinations\n")
            lines.append(
                "In Lenormand, adjacent cards often interact and modify each other's meanings. "
                "Look at pairs and clusters to refine your understanding.\n"
            )
        
        # Grand Tableau note
        if reading.spread_type == "grand_tableau":
            lines.append(self.add_note(
                "Grand Tableau uses all 36 cards. This comprehensive spread reveals all aspects of a situation with great detail."
            ))
        
        return "".join(lines)
    
    def add_note(self, text: str) -> str:
        """Add a general note.
        
        Args:
            text: Note text
            
        Returns:
            Formatted note
        """
        return f"\n📝 **Note**: {text}\n"
