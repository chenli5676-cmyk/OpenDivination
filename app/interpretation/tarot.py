"""Tarot interpretation module."""

from typing import Dict
from app.interpretation.base import BaseInterpreter
from app.engines.tarot import TarotSpread, TarotOrientation


class TarotInterpreter(BaseInterpreter):
    """Interpreter for Tarot readings."""

    POSITION_MEANINGS = {
        "Past": "Historical context, foundations, origins",
        "Present": "Current state, immediate circumstances",
        "Future": "Likely outcome, emerging trends",
        "Challenge": "Obstacle, difficulty, area of growth",
        "Situation": "Overall environment, context",
        "Outcome": "Final result, resolution",
    }

    def _load_templates(self) -> None:
        """Load Tarot interpretation templates."""
        self.templates = {
            "intro": "Tarot Reading Interpretation",
            "spread_info": "Spread Information",
        }

    def interpret(self, spread: TarotSpread) -> str:
        """Interpret a Tarot spread.
        
        Args:
            spread: TarotSpread object
            
        Returns:
            Interpretation text
        """
        lines = []
        
        # Header
        lines.append("# Tarot Reading\n")
        lines.append(f"**Spread**: {spread.spread_name}")
        lines.append(f"**Reading Time**: {spread.timestamp.strftime('%Y-%m-%d %H:%M')}\n")
        
        if spread.question:
            lines.append(f"**Question**: {spread.question}\n")
        
        # Card-by-card analysis
        lines.append("## Card Analysis\n")
        
        for position in spread.positions:
            card = position.card
            orientation_emoji = "⬆️" if card.orientation == TarotOrientation.UPRIGHT else "⬇️"
            meaning = card.meaning_upright if card.orientation == TarotOrientation.UPRIGHT else card.meaning_reversed
            
            lines.append(f"### {position.position_number}. {position.position_name}")
            lines.append(f"**{card.name}** {orientation_emoji}\n")
            lines.append(f"*{card.arcana_type} Arcana* | {meaning}\n")
        
        # Overall interpretation
        lines.append("## Overall Narrative")
        lines.append(
            "Read the cards in sequence to understand the narrative of your situation. "
            "Notice which Arcana types dominate (Major shows life lessons, Minor shows daily events). "
            "Card interactions and reversals add nuance to the reading.\n"
        )
        
        return "".join(lines)
