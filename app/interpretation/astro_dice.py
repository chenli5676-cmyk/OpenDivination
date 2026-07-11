"""Astro Dice interpretation module."""

from typing import Dict, Any, List
from app.interpretation.base import BaseInterpreter, InterpretationRequest, InterpretationResponse


class AstroDiceInterpreter(BaseInterpreter):
    """Interpreter for Astro Dice readings."""

    # Planetary energies and their meanings
    PLANETARY_MEANINGS = {
        "Sun": "Identity, consciousness, vital energy, core self",
        "Moon": "Emotions, instincts, subconscious, nurturing",
        "Mercury": "Communication, intellect, analytical mind",
        "Venus": "Love, beauty, values, relationships",
        "Mars": "Action, passion, conflict, drive",
        "Jupiter": "Expansion, luck, wisdom, abundance",
        "Saturn": "Discipline, limitation, responsibility, karma",
        "Uranus": "Innovation, revolution, unexpected change",
        "Neptune": "Dreams, spirituality, intuition, dissolution",
        "Pluto": "Transformation, power, death/rebirth, intensity",
        "Chiron": "Healing, wounds, growth, bridging",
        "Moon's Node": "Destiny, purpose, karmic direction",
    }

    def __init__(self):
        """Initialize Astro Dice interpreter."""
        super().__init__()
        self.planetary_meanings = self.PLANETARY_MEANINGS

    def interpret(self, request: InterpretationRequest) -> InterpretationResponse:
        """Generate Astro Dice interpretation.
        
        Args:
            request: InterpretationRequest containing die rolls
            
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
        """Generate brief Astro Dice interpretation."""
        positions = context.get("positions", [])
        if positions:
            return " + ".join(positions)
        return "No planetary positions drawn."

    def _get_medium_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate medium-level Astro Dice interpretation."""
        positions = context.get("positions", [])
        rolls = context.get("rolls", [])

        lines = ["Astrological Dice Influence:\n"]

        for i, (position, roll) in enumerate(zip(positions, rolls)):
            meaning = self.planetary_meanings.get(position, "Unknown meaning")
            lines.append(f"{i + 1}. {position} (Roll: {roll})")
            lines.append(f"   → {meaning}")

        if len(positions) > 1:
            lines.append(f"\nPlanetary Combination:")
            lines.append("These planetary energies interact to shape the current situation.")

        return "\n".join(lines)

    def _get_detailed_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate detailed Astro Dice interpretation."""
        return self._get_medium_interpretation(context) + "\n\nAstrological synergy and planetary aspects..."

    def _extract_keywords(self, context: Dict[str, Any]) -> List[str]:
        """Extract keywords from Astro Dice reading."""
        positions = context.get("positions", [])
        return positions if isinstance(positions, list) else []

    def _generate_advice(self, context: Dict[str, Any]) -> str:
        """Generate Astro Dice advice."""
        positions = context.get("positions", [])

        challenging_planets = ["Saturn", "Mars", "Pluto"]
        beneficial_planets = ["Jupiter", "Venus", "Sun"]

        challenging_count = sum(1 for p in positions if p in challenging_planets)
        beneficial_count = sum(1 for p in positions if p in beneficial_planets)

        if challenging_count > beneficial_count:
            return "Challenging planetary influences are strong. Use discipline and awareness to navigate."
        elif beneficial_count > challenging_count:
            return "Beneficial planetary energies support your endeavors. Seize opportunities aligned with your values."
        else:
            return "Balanced planetary energies suggest equilibrium. Both challenges and opportunities are present."
