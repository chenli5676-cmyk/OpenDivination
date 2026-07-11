"""Qimen interpretation module."""

from typing import Dict, Any, List
from app.interpretation.base import BaseInterpreter, InterpretationRequest, InterpretationResponse


class QimenInterpreter(BaseInterpreter):
    """Interpreter for Qimen Dunjia readings."""

    # Gate meanings
    GATE_MEANINGS = {
        "休": {
            "upright": "Rest, recovery, retreat",
            "advice": "This is a time for rest and consolidation. Avoid major actions.",
        },
        "生": {
            "upright": "Growth, expansion, new beginnings",
            "advice": "This is favorable for new projects and initiatives.",
        },
        "伤": {
            "upright": "Injury, damage, conflict",
            "advice": "Caution is needed. Avoid confrontation and risky decisions.",
        },
        "杈": {
            "upright": "Blockage, closure, stagnation",
            "advice": "Things are blocked. Patience and waiting are required.",
        },
        "阀": {
            "upright": "Leisure, openness, vacancy",
            "advice": "A time for reflection and planning without external pressure.",
        },
        "五": {
            "upright": "Equilibrium, neutrality, balance",
            "advice": "Situations are balanced. Any action will have mixed results.",
        },
        "开": {
            "upright": "Opening, breakthrough, expansion",
            "advice": "This is favorable for new ventures and opportunities.",
        },
        "惊": {
            "upright": "Surprise, shock, sudden change",
            "advice": "Unexpected developments are likely. Stay flexible and alert.",
        },
    }

    # Star meanings
    STAR_MEANINGS = {
        "蒲": "Positive energy, auspiciousness",
        "羅": "Negativity, obstacles, setbacks",
        "光": "Brightness, clarity, illumination",
        "丁": "Completion, arrival, conjunction",
        "奇": "Oddness, strangeness, irregularity",
        "悲": "Sadness, sorrow, depression",
        "辔": "Deviation, divergence, separation",
        "败": "Defeat, loss, failure",
    }

    def __init__(self):
        """Initialize Qimen interpreter."""
        super().__init__()
        self.gate_meanings = self.GATE_MEANINGS
        self.star_meanings = self.STAR_MEANINGS

    def interpret(self, request: InterpretationRequest) -> InterpretationResponse:
        """Generate Qimen interpretation.
        
        Args:
            request: InterpretationRequest containing chart data
            
        Returns:
            InterpretationResponse
        """
        context = request.context
        detail_level = request.detail_level

        # Extract key information
        used_gate = context.get("used_gate", "")
        used_star = context.get("used_star", "")
        chart_type = context.get("chart_type", "Yang")

        # Generate interpretation based on detail level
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
        """Generate brief Qimen interpretation."""
        used_gate = context.get("used_gate", "")
        used_star = context.get("used_star", "")

        gate_info = self.gate_meanings.get(used_gate, {})
        star_info = self.star_meanings.get(used_star, "Unknown")

        lines = [
            f"Gate {used_gate}: {gate_info.get('upright', 'Unknown')}",
            f"Star {used_star}: {star_info}",
        ]
        return " ".join(lines)

    def _get_medium_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate medium-level Qimen interpretation."""
        used_gate = context.get("used_gate", "")
        used_star = context.get("used_star", "")
        chart_type = context.get("chart_type", "Yang")

        gate_info = self.gate_meanings.get(used_gate, {})
        star_info = self.star_meanings.get(used_star, "Unknown")

        lines = [
            f"Chart Type: {chart_type}",
            f"Gate {used_gate}: {gate_info.get('upright', 'Unknown')}",
            f"Star {used_star}: {star_info}",
            f"\nCombined Meaning:",
            f"The combination of Gate {used_gate} and Star {used_star} suggests...",
            gate_info.get("advice", "Consider the current conditions carefully."),
        ]
        return "\n".join(lines)

    def _get_detailed_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate detailed Qimen interpretation."""
        # Would include palace analysis, hidden stems, etc.
        return self._get_medium_interpretation(context) + "\n\nDetailed palace analysis..."

    def _extract_keywords(self, context: Dict[str, Any]) -> List[str]:
        """Extract keywords from Qimen reading."""
        used_gate = context.get("used_gate", "")
        used_star = context.get("used_star", "")
        chart_type = context.get("chart_type", "")

        keywords = [used_gate, used_star, chart_type]

        # Add gate-specific keywords
        gate_keywords_map = {
            "休": ["rest", "recovery", "waiting"],
            "生": ["growth", "expansion", "new beginning"],
            "伤": ["conflict", "difficulty", "obstacle"],
            "杈": ["blockage", "closure", "stagnation"],
            "阀": ["leisure", "planning", "reflection"],
            "五": ["balance", "neutrality", "equilibrium"],
            "开": ["opening", "breakthrough", "expansion"],
            "惊": ["surprise", "shock", "change"],
        }

        keywords.extend(gate_keywords_map.get(used_gate, []))
        return keywords

    def _generate_advice(self, context: Dict[str, Any]) -> str:
        """Generate Qimen advice."""
        used_gate = context.get("used_gate", "")
        gate_info = self.gate_meanings.get(used_gate, {})
        return gate_info.get("advice", "Proceed mindfully with awareness of the current conditions.")
