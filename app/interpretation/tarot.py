"""Tarot interpretation module."""

from typing import Dict, Any, List
from app.interpretation.base import BaseInterpreter, InterpretationRequest, InterpretationResponse


class TarotInterpreter(BaseInterpreter):
    """Interpreter for Tarot readings."""

    # Card archetypal meanings
    ARCHETYPE_MEANINGS = {
        "The Fool": "New beginnings, faith, potential",
        "The Magician": "Manifestation, resourcefulness, willpower",
        "The High Priestess": "Intuition, sacred knowledge, mystery",
        "The Empress": "Fertility, abundance, nurturing",
        "The Emperor": "Authority, leadership, control",
    }

    # Spread position interpretations
    SPREAD_POSITIONS = {
        "Past": "Foundation and influences leading to this moment",
        "Present": "Current situation and energies at play",
        "Future": "Likely developments and possible outcomes",
        "Challenge": "Obstacles and areas for growth",
        "Foundation": "Underlying beliefs and values",
    }

    def __init__(self):
        """Initialize Tarot interpreter."""
        super().__init__()
        self.archetype_meanings = self.ARCHETYPE_MEANINGS
        self.spread_positions = self.SPREAD_POSITIONS

    def interpret(self, request: InterpretationRequest) -> InterpretationResponse:
        """Generate Tarot interpretation.
        
        Args:
            request: InterpretationRequest containing spread data
            
        Returns:
            InterpretationResponse
        """
        context = request.context
        detail_level = request.detail_level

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
        """Generate brief Tarot interpretation."""
        cards = context.get("cards", [])
        spread_type = context.get("spread_type", "unknown")

        if cards:
            card_names = [card.get("name", "Unknown") for card in cards]
            return f"{spread_type} spread: {', '.join(card_names)}"
        return "No cards in spread."

    def _get_medium_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate medium-level Tarot interpretation."""
        cards = context.get("cards", [])
        positions = context.get("positions", [])
        spread_type = context.get("spread_type", "unknown")

        lines = [f"Tarot {spread_type} Spread:\n"]

        for i, (card, position) in enumerate(zip(cards, positions)):
            card_name = card.get("name", "Unknown")
            orientation = "(Upright)" if card.get("orientation") == "Upright" else "(Reversed)"
            meaning = card.get("meaning", "See card details")

            lines.append(f"{position}: {card_name} {orientation}")
            lines.append(f"  → {meaning}")

        return "\n".join(lines)

    def _get_detailed_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate detailed Tarot interpretation."""
        return self._get_medium_interpretation(context) + "\n\nDetailed card interactions and influences..."

    def _extract_keywords(self, context: Dict[str, Any]) -> List[str]:
        """Extract keywords from Tarot reading."""
        cards = context.get("cards", [])
        keywords = []

        for card in cards:
            name = card.get("name", "")
            if name:
                keywords.append(name)
            arcana = card.get("arcana_type", "")
            if arcana:
                keywords.append(arcana)

        return keywords

    def _generate_advice(self, context: Dict[str, Any]) -> str:
        """Generate Tarot advice."""
        cards = context.get("cards", [])
        reversed_count = sum(1 for card in cards if card.get("orientation") == "Reversed")

        if reversed_count > len(cards) // 2:
            return "Many reversed cards suggest inner work and reflection. Consider what needs attention within you."
        else:
            return "The cards suggest positive flow. Trust the process and take aligned action."
