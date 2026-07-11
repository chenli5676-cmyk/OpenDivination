"""Rune interpretation module."""

from typing import Dict, Any, List
from app.interpretation.base import BaseInterpreter, InterpretationRequest, InterpretationResponse


class RuneInterpreter(BaseInterpreter):
    """Interpreter for Rune readings."""

    # Rune meanings
    RUNE_MEANINGS = {
        "Fehu": "Wealth, abundance, material success",
        "Uruz": "Strength, power, wild nature",
        "Thurisaz": "Giant, gateway, defense, challenge",
        "Ansuz": "Wisdom, communication, clarity",
        "Raido": "Journey, communication, progress",
        "Kenaz": "Fire, creativity, torch bearer",
        "Gebo": "Gift, exchange, partnership",
        "Wunjo": "Joy, harmony, pleasure",
    }

    def __init__(self):
        """Initialize Rune interpreter."""
        super().__init__()
        self.rune_meanings = self.RUNE_MEANINGS

    def interpret(self, request: InterpretationRequest) -> InterpretationResponse:
        """Generate Rune interpretation.
        
        Args:
            request: InterpretationRequest containing rune data
            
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
        """Generate brief Rune interpretation."""
        runes = context.get("runes", [])
        if runes:
            meanings = [self.rune_meanings.get(rune, rune) for rune in runes]
            return " + ".join(meanings)
        return "No runes drawn."

    def _get_medium_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate medium-level Rune interpretation."""
        runes = context.get("runes", [])
        reversed_positions = context.get("reversed_positions", [])

        lines = ["Runes Drawn:\n"]

        for i, rune in enumerate(runes):
            position = i + 1
            orientation = "(Reversed)" if position in reversed_positions else "(Upright)"
            meaning = self.rune_meanings.get(rune, "Unknown meaning")

            lines.append(f"{position}. {rune} {orientation}")
            lines.append(f"   → {meaning}")

        return "\n".join(lines)

    def _get_detailed_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate detailed Rune interpretation."""
        return self._get_medium_interpretation(context) + "\n\nRunic significance and elder futhark wisdom..."

    def _extract_keywords(self, context: Dict[str, Any]) -> List[str]:
        """Extract keywords from Rune reading."""
        runes = context.get("runes", [])
        return runes if isinstance(runes, list) else []

    def _generate_advice(self, context: Dict[str, Any]) -> str:
        """Generate Rune advice."""
        reversed_count = len(context.get("reversed_positions", []))
        total_runes = len(context.get("runes", []))

        if reversed_count > 0:
            return f"The reversed runes ({reversed_count}) suggest challenges or inverted energies. Reflect on what needs to be released."
        else:
            return "All upright runes indicate forward momentum and aligned energy. Trust your path."
