"""Lenormand interpretation module."""

from typing import Dict, Any, List
from app.interpretation.base import BaseInterpreter, InterpretationRequest, InterpretationResponse


class LenormandInterpreter(BaseInterpreter):
    """Interpreter for Lenormand card readings."""

    # Card meanings
    CARD_MEANINGS = {
        "Rider": "News, movement, progress",
        "Clover": "Luck, happiness, small fortune",
        "Ship": "Journey, travel, change, transition",
        "House": "Home, family, stability",
        "Tree": "Health, growth, strength",
        "Clouds": "Confusion, obscurity, uncertainty",
        "Snake": "Deception, complications, enemies",
        "Coffin": "Endings, closure, finality",
        "Bouquet": "Gifts, love, beauty, pleasure",
        "Whip": "Conflict, tension, punishment",
        "Heart": "Love, affection, emotions",
        "Ring": "Commitment, contracts, promises",
        "Sun": "Success, happiness, clarity, energy",
        "Moon": "Emotions, cycles, intuition",
        "Key": "Success, solution, certainty",
        "Fish": "Money, abundance, business",
    }

    def __init__(self):
        """Initialize Lenormand interpreter."""
        super().__init__()
        self.card_meanings = self.CARD_MEANINGS

    def interpret(self, request: InterpretationRequest) -> InterpretationResponse:
        """Generate Lenormand interpretation.
        
        Args:
            request: InterpretationRequest containing card data
            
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
        """Generate brief Lenormand interpretation."""
        cards = context.get("cards", [])
        if cards:
            meanings = [self.card_meanings.get(card, card) for card in cards]
            return " → ".join(meanings)
        return "No cards drawn."

    def _get_medium_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate medium-level Lenormand interpretation."""
        cards = context.get("cards", [])
        spread_type = context.get("spread_type", "unknown")

        lines = [f"Lenormand {spread_type} Spread:\n"]

        for i, card in enumerate(cards):
            meaning = self.card_meanings.get(card, "Unknown meaning")
            lines.append(f"{i + 1}. {card}: {meaning}")

        if len(cards) > 1:
            lines.append(f"\nCombined Reading:")
            lines.append("The sequence suggests a flowing narrative from left to right.")

        return "\n".join(lines)

    def _get_detailed_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate detailed Lenormand interpretation."""
        return self._get_medium_interpretation(context) + "\n\nCard interactions and positional significance..."

    def _extract_keywords(self, context: Dict[str, Any]) -> List[str]:
        """Extract keywords from Lenormand reading."""
        cards = context.get("cards", [])
        return cards if isinstance(cards, list) else []

    def _generate_advice(self, context: Dict[str, Any]) -> str:
        """Generate Lenormand advice."""
        cards = context.get("cards", [])
        negative_cards = [card for card in cards if card in ["Clouds", "Snake", "Coffin", "Whip"]]

        if negative_cards:
            return "Challenge cards are present. Address obstacles directly and seek clarity."
        else:
            return "The reading shows positive flow. Move forward with confidence."
