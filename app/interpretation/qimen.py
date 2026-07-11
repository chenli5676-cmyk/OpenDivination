"""Qimen interpretation module."""

from typing import Dict, List, Optional
from app.interpretation.base import BaseInterpreter
from app.engines.qimen import QimenChart


class QimenInterpreter(BaseInterpreter):
    """Interpreter for Qimen Dunjia readings."""

    GATE_MEANINGS = {
        "休": {
            "name": "Rest Gate",
            "meaning": "Rest, stillness, inaction",
            "advice": "This is a time for rest and recovery. Avoid major decisions.",
        },
        "生": {
            "name": "Life Gate",
            "meaning": "Growth, expansion, birth",
            "advice": "Good time for new initiatives and growth.",
        },
        "伤": {
            "name": "Injury Gate",
            "meaning": "Injury, harm, difficulty",
            "advice": "Be cautious and careful in this period.",
        },
        "杈": {
            "name": "Barrier Gate",
            "meaning": "Obstruction, blockage, limitation",
            "advice": "Patience is required. Don't force issues.",
        },
        "阀": {
            "name": "Leisure Gate",
            "meaning": "Leisure, relaxation, planning",
            "advice": "Good time for reflection and planning.",
        },
        "五": {
            "name": "Five Gate",
            "meaning": "Balance, equilibrium, neutrality",
            "advice": "Neutral energy. Maintain balance.",
        },
        "开": {
            "name": "Open Gate",
            "meaning": "Opening, breakthrough, success",
            "advice": "Favorable time for progress and expansion.",
        },
        "惊": {
            "name": "Shock Gate",
            "meaning": "Surprise, shock, change",
            "advice": "Be prepared for unexpected developments.",
        },
    }

    STAR_MEANINGS = {
        "蒲": "Prosperity, wealth, growth",
        "羅": "Misfortune, difficulty, challenge",
        "光": "Brightness, clarity, illumination",
        "丁": "Stability, order, structure",
        "奇": "Strangeness, peculiarity, oddity",
        "悲": "Sorrow, sadness, melancholy",
        "辔": "Abundance, wealth, prosperity",
        "败": "Defeat, failure, misfortune",
        "懒": "Laziness, inertia, stagnation",
    }

    def _load_templates(self) -> None:
        """Load Qimen interpretation templates."""
        self.templates = {
            "intro": "Qimen Dunjia Analysis",
            "gate_section": "Gate Analysis",
            "star_section": "Star Influence",
            "recommendation": "Recommendations",
        }

    def interpret(self, chart: QimenChart) -> str:
        """Interpret a Qimen chart.
        
        Args:
            chart: QimenChart object
            
        Returns:
            Interpretation text
        """
        lines = []
        
        # Header
        lines.append("# Qimen Dunjia (奇门遁甲) Reading\n")
        lines.append(f"**Reading Time**: {chart.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"**Chart Type**: {chart.chart_type}\n")
        
        # Basic information
        lines.append("## Time Information")
        lines.append(self.format_list([
            f"Year: {chart.year_ganzhi}",
            f"Month: {chart.month_ganzhi}",
            f"Day: {chart.day_ganzhi}",
            f"Hour: {chart.hour_ganzhi}",
        ]))
        
        # Gate interpretation
        lines.append("## Used Gate")
        gate_info = self.GATE_MEANINGS.get(chart.used_gate, {})
        if gate_info:
            lines.append(f"**{gate_info['name']}** - {chart.used_gate}\n")
            lines.append(f"{gate_info['meaning']}\n")
        
        # Star interpretation
        lines.append("## Used Star")
        star_meaning = self.STAR_MEANINGS.get(chart.used_star, "Unknown meaning")
        lines.append(f"{chart.used_star}: {star_meaning}\n")
        
        # Central palace analysis
        if chart.central_palace:
            lines.append("## Central Palace (Core Situation)")
            cp = chart.central_palace
            lines.append(self.format_list([
                f"Gate: {cp.gate}",
                f"Star: {cp.star}",
                f"Heavenly Stem: {cp.heaven_stem}",
                f"Earthly Branch: {cp.earth_branch}",
            ]))
        
        # Recommendations
        lines.append(self.add_recommendation(
            f"Focus on the {gate_info.get('name', 'current')} energy. "
            f"{gate_info.get('advice', 'Proceed with awareness.')}"
        ))
        
        return "".join(lines)
