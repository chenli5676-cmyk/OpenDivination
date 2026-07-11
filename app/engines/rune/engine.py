"""Rune divination engine."""

from datetime import datetime
from typing import List
from app.core.randomizer import Randomizer
from app.engines.rune import (
    RuneReading,
    RuneReadingRequest,
    RuneReadingResponse,
)


class RuneEngine:
    """Rune divination engine.
    
    Elder Futhark runes (24 runes) for divination.
    """

    # 24 Elder Futhark runes
    RUNES = [
        "Fehu",  # 0
        "Uruz",
        "Thurisaz",
        "Ansuz",
        "Raido",
        "Kenaz",
        "Gebo",
        "Wunjo",
        "Hagalaz",
        "Nauthiz",  # 10
        "Isa",
        "Jera",
        "Eihwaz",
        "Perthro",
        "Algiz",
        "Sowulo",
        "Tiwaz",
        "Berkano",
        "Ehwaz",
        "Mannaz",  # 20
        "Laguz",
        "Ingwaz",
        "Othila",
        "Blank",  # 24 - often included as "blank rune"
    ]

    # Rune meanings
    RUNE_MEANINGS = {
        "Fehu": {"upright": "Wealth, abundance, prosperity", "reversed": "Loss, poverty, greed"},
        "Uruz": {"upright": "Strength, power, vitality", "reversed": "Weakness, vulnerability"},
        "Thurisaz": {"upright": "Defense, protection, challenge", "reversed": "Passivity, weakness"},
        "Ansuz": {"upright": "Communication, wisdom, clarity", "reversed": "Confusion, silence"},
        "Raido": {"upright": "Journey, travel, progress", "reversed": "Stagnation, delays"},
        "Kenaz": {"upright": "Fire, energy, creativity", "reversed": "Loss of energy, darkness"},
        "Gebo": {"upright": "Gift, giving, exchange", "reversed": "Imbalance, debt"},
        "Wunjo": {"upright": "Joy, happiness, harmony", "reversed": "Sorrow, discord"},
        "Hagalaz": {"upright": "Change, disruption, crisis", "reversed": "Stagnation"},
        "Nauthiz": {"upright": "Necessity, hardship, constraint", "reversed": "Frustration"},
        "Isa": {"upright": "Ice, stillness, reflection", "reversed": "Thawing, movement"},
        "Jera": {"upright": "Harvest, cycles, justice", "reversed": "Delay, injustice"},
        "Eihwaz": {"upright": "Endurance, protection, challenge", "reversed": "Weakness"},
        "Perthro": {"upright": "Mystery, secrets, hidden things", "reversed": "Revelation, exposure"},
        "Algiz": {"upright": "Protection, defense, alert", "reversed": "Vulnerability, danger"},
        "Sowulo": {"upright": "Sun, success, energy", "reversed": "Darkness, failure"},
        "Tiwaz": {"upright": "Victory, warrior, justice", "reversed": "Defeat, injustice"},
        "Berkano": {"upright": "Growth, rebirth, new beginnings", "reversed": "Stagnation"},
        "Ehwaz": {"upright": "Horse, movement, harmony", "reversed": "Discord, stagnation"},
        "Mannaz": {"upright": "Human, self, mankind", "reversed": "Selfishness, weakness"},
        "Laguz": {"upright": "Water, intuition, flow", "reversed": "Stagnation, confusion"},
        "Ingwaz": {"upright": "Fertility, potential, new growth", "reversed": "Stagnation"},
        "Othila": {"upright": "Home, property, inheritance", "reversed": "Loss, displacement"},
        "Blank": {"upright": "Potential, new beginnings", "reversed": "Unknown"},
    }

    def __init__(self):
        """Initialize Rune engine."""
        self.randomizer = Randomizer()
        self.runes = self.RUNES

    def _draw_runes(self, count: int) -> List[str]:
        """Draw runes without replacement.
        
        Args:
            count: Number of runes to draw
            
        Returns:
            List of rune names
        """
        drawn_indices = self.randomizer.sample(list(range(len(self.runes))), k=count)
        return [self.runes[i] for i in drawn_indices]

    def _get_reversed_positions(self, count: int) -> List[int]:
        """Randomly determine which runes are reversed.
        
        Args:
            count: Number of runes
            
        Returns:
            List of reversed positions
        """
        reversed_positions = []
        for i in range(count):
            if self.randomizer.randint(0, 1) == 1:
                reversed_positions.append(i + 1)
        return reversed_positions

    def generate_reading(self, request: RuneReadingRequest) -> RuneReadingResponse:
        """Generate a Rune divination reading.
        
        Args:
            request: RuneReadingRequest
            
        Returns:
            RuneReadingResponse
        """
        try:
            # Determine number of runes based on spread type
            spread_configs = {
                "single": 1,
                "three": 3,
                "five": 5,
                "cast": 9,  # Random cast
            }

            count = spread_configs.get(request.spread_type, 1)

            # Draw runes
            runes_drawn = self._draw_runes(count)

            # Determine reversed positions
            reversed_positions = self._get_reversed_positions(count)

            # Create reading
            reading = RuneReading(
                timestamp=request.timestamp or datetime.now(),
                runes_drawn=runes_drawn,
                reversed_positions=reversed_positions,
                spread_type=request.spread_type,
                question=request.question,
            )

            # Generate interpretation
            interpretation = self._generate_interpretation(reading, request)
            reading.interpretation = interpretation

            return RuneReadingResponse(
                success=True,
                reading=reading,
            )

        except Exception as e:
            return RuneReadingResponse(
                success=False,
                error=str(e),
            )

    def _generate_interpretation(self, reading: RuneReading, request: RuneReadingRequest) -> str:
        """Generate interpretation of reading.
        
        Args:
            reading: RuneReading
            request: RuneReadingRequest
            
        Returns:
            Interpretation text
        """
        lines = []
        lines.append(f"Rune Reading - {reading.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"Spread: {reading.spread_type}")
        
        if request.question:
            lines.append(f"Question: {request.question}")
        
        lines.append("\nRunes:")
        for i, rune in enumerate(reading.runes_drawn):
            position = i + 1
            orientation = "(Reversed)" if position in reading.reversed_positions else "(Upright)"
            
            meanings = self.RUNE_MEANINGS.get(rune, {"upright": "Unknown", "reversed": "Unknown"})
            if position in reading.reversed_positions:
                meaning = meanings["reversed"]
            else:
                meaning = meanings["upright"]
            
            lines.append(f"  {position}. {rune} {orientation}")
            lines.append(f"     → {meaning}")
        
        return "\n".join(lines)
