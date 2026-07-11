"""Astro Dice divination engine."""

from datetime import datetime
from typing import List
from app.core.randomizer import Randomizer
from app.engines.astro_dice import (
    AstroDiceResult,
    AstroDiceReadingRequest,
    AstroDiceReadingResponse,
)


class AstroDiceEngine:
    """Astro Dice divination engine.
    
    Combines astrological principles with dice rolling.
    Each die face represents astrological positions or planetary influences.
    """

    # Astrological positions (7 visible planets + luminary combinations)
    POSITIONS = [
        "Sun",       # 1 - Self, identity, core being
        "Moon",      # 2 - Emotions, instincts, inner world
        "Mercury",   # 3 - Communication, intellect, short journeys
        "Venus",     # 4 - Love, beauty, harmony, values
        "Mars",      # 5 - Action, passion, conflict, drive
        "Jupiter",   # 6 - Expansion, luck, wisdom, fortune
        "Saturn",    # 7 - Limitation, discipline, time, karma
        "Uranus",    # 8 - Revolution, innovation, sudden change
        "Neptune",   # 9 - Dreams, spirituality, dissolution
        "Pluto",     # 10 - Transformation, death/rebirth, power
        "Chiron",    # 11 - Healing, wounded healer, growth
        "Moon's Node", # 12 - Destiny, life path, karmic direction
    ]

    # Position meanings
    POSITION_MEANINGS = {
        "Sun": "Core identity, consciousness, vital force, ego",
        "Moon": "Emotions, intuition, habits, subconscious, nurturing",
        "Mercury": "Mind, communication, logic, learning, siblings",
        "Venus": "Love, beauty, pleasure, values, relationships",
        "Mars": "Action, passion, conflict, aggression, courage",
        "Jupiter": "Expansion, luck, wisdom, generosity, excess",
        "Saturn": "Limitation, discipline, responsibility, time, karma",
        "Uranus": "Revolution, innovation, rebellion, freedom, change",
        "Neptune": "Dreams, spirituality, illusion, compassion, dissolution",
        "Pluto": "Transformation, power, death/rebirth, intensity, control",
        "Chiron": "Healing, wounds, growth, bridge, wholeness",
        "Moon's Node": "Destiny, karmic path, growth direction, purpose",
    }

    def __init__(self):
        """Initialize Astro Dice engine."""
        self.randomizer = Randomizer()
        self.positions = self.POSITIONS

    def _roll_astro_dice(self, num_dice: int) -> List[int]:
        """Roll astro dice (d12).
        
        Args:
            num_dice: Number of dice to roll
            
        Returns:
            List of dice results (1-12)
        """
        return self.randomizer.dice(sides=12, rolls=num_dice)

    def _rolls_to_positions(self, rolls: List[int]) -> List[str]:
        """Convert dice rolls to astrological positions.
        
        Args:
            rolls: Dice roll results
            
        Returns:
            List of astrological positions
        """
        positions = []
        for roll in rolls:
            if 1 <= roll <= len(self.positions):
                positions.append(self.positions[roll - 1])
            else:
                positions.append(f"Unknown ({roll})")
        return positions

    def generate_reading(self, request: AstroDiceReadingRequest) -> AstroDiceReadingResponse:
        """Generate an Astro Dice reading.
        
        Args:
            request: AstroDiceReadingRequest
            
        Returns:
            AstroDiceReadingResponse
        """
        try:
            # Roll dice
            rolls = self._roll_astro_dice(request.num_dice)

            # Convert to positions
            positions = self._rolls_to_positions(rolls)

            # Create result
            result = AstroDiceResult(
                timestamp=request.timestamp or datetime.now(),
                rolls=rolls,
                positions=positions,
                question=request.question,
            )

            # Generate interpretation
            interpretation = self._generate_interpretation(result, request)
            result.interpretation = interpretation

            return AstroDiceReadingResponse(
                success=True,
                result=result,
            )

        except Exception as e:
            return AstroDiceReadingResponse(
                success=False,
                error=str(e),
            )

    def _generate_interpretation(self, result: AstroDiceResult, request: AstroDiceReadingRequest) -> str:
        """Generate interpretation of astro dice reading.
        
        Args:
            result: AstroDiceResult
            request: AstroDiceReadingRequest
            
        Returns:
            Interpretation text
        """
        lines = []
        lines.append(f"Astro Dice Reading - {result.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"Dice Rolled: {result.num_dice if hasattr(result, 'num_dice') else len(result.rolls)}")
        
        if request.question:
            lines.append(f"Question: {request.question}")
        
        lines.append("\nAstrological Positions:")
        for i, (roll, position) in enumerate(zip(result.rolls, result.positions)):
            meaning = self.POSITION_MEANINGS.get(position, "Unknown meaning")
            lines.append(f"  {i + 1}. {position} (Roll: {roll})")
            lines.append(f"     → {meaning}")
        
        lines.append("\nInterpretation:")
        lines.append("Consider how these planetary energies interact and influence your question.")
        
        return "\n".join(lines)
