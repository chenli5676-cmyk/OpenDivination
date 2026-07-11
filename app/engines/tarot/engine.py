"""Tarot reading engine."""

from datetime import datetime
from typing import List, Dict, Optional
from app.core.randomizer import Randomizer
from app.engines.tarot import (
    TarotCard,
    TarotOrientation,
    TarotPosition,
    TarotSpread,
    TarotSpreadType,
    TarotReadingRequest,
    TarotReadingResponse,
)


class TarotEngine:
    """Tarot reading engine.
    
    Supports multiple spreads and card orientations.
    """

    # Standard 78-card tarot deck (simplified)
    TAROT_DECK = [
        # Major Arcana (0-21)
        {"name": "The Fool", "number": 0, "arcana": "Major", "suit": None},
        {"name": "The Magician", "number": 1, "arcana": "Major", "suit": None},
        {"name": "The High Priestess", "number": 2, "arcana": "Major", "suit": None},
        {"name": "The Empress", "number": 3, "arcana": "Major", "suit": None},
        {"name": "The Emperor", "number": 4, "arcana": "Major", "suit": None},
        # ... (rest of major arcana would be here)
        # Minor Arcana (22-77)
        {"name": "Ace of Cups", "number": 22, "arcana": "Minor", "suit": "Cups"},
        {"name": "Two of Cups", "number": 23, "arcana": "Minor", "suit": "Cups"},
        # ... (rest of minor arcana would be here)
    ]

    # Spread position meanings
    SPREADS = {
        TarotSpreadType.SINGLE_CARD: {
            "name": "Single Card",
            "positions": ["Overall Energy"],
        },
        TarotSpreadType.THREE_CARD: {
            "name": "Three Card",
            "positions": ["Past", "Present", "Future"],
        },
        TarotSpreadType.PAST_PRESENT_FUTURE: {
            "name": "Past-Present-Future",
            "positions": ["Past", "Present", "Future"],
        },
        TarotSpreadType.CELTIC_CROSS: {
            "name": "Celtic Cross",
            "positions": [
                "Situation",
                "Challenge",
                "Foundation",
                "Past",
                "Possible Future",
                "Near Future",
                "You",
                "External Influences",
                "Hopes/Fears",
                "Outcome",
            ],
        },
    }

    def __init__(self):
        """Initialize tarot engine."""
        self.randomizer = Randomizer()
        self.deck = self.TAROT_DECK

    def _get_card_meanings(self, card_number: int) -> Dict[str, str]:
        """Get meanings for a card.
        
        Args:
            card_number: Card number (0-77)
            
        Returns:
            Dictionary with upright and reversed meanings
        """
        # Simplified meanings
        card_meanings = {
            0: {"upright": "New beginnings, adventure", "reversed": "Recklessness, naivety"},
            1: {"upright": "Manifestation, power", "reversed": "Manipulation, untapped potential"},
            2: {"upright": "Intuition, inner voice", "reversed": "Silence, ignorance"},
            3: {"upright": "Fertility, abundance", "reversed": "Creative block, miscarriage"},
            4: {"upright": "Authority, structure", "reversed": "Tyranny, rigidity"},
        }
        
        if card_number in card_meanings:
            return card_meanings[card_number]
        else:
            return {"upright": "Card meaning", "reversed": "Reversed meaning"}

    def _draw_cards(self, count: int) -> List[int]:
        """Draw cards without replacement.
        
        Args:
            count: Number of cards to draw
            
        Returns:
            List of card numbers
        """
        return self.randomizer.sample(list(range(78)), k=count)

    def _get_orientation(self) -> TarotOrientation:
        """Randomly determine card orientation.
        
        Returns:
            TarotOrientation (upright or reversed)
        """
        return (
            TarotOrientation.UPRIGHT
            if self.randomizer.randint(0, 1) == 0
            else TarotOrientation.REVERSED
        )

    def generate_reading(self, request: TarotReadingRequest) -> TarotReadingResponse:
        """Generate a tarot reading.
        
        Args:
            request: TarotReadingRequest
            
        Returns:
            TarotReadingResponse
        """
        try:
            # Get spread info
            spread_info = self.SPREADS.get(request.spread_type)
            if not spread_info:
                raise ValueError(f"Unknown spread type: {request.spread_type}")

            # Draw cards
            position_count = len(spread_info["positions"])
            card_numbers = self._draw_cards(position_count)

            # Create positions with cards
            positions = []
            for i, card_num in enumerate(card_numbers):
                orientation = self._get_orientation()
                meanings = self._get_card_meanings(card_num)

                card = TarotCard(
                    name=f"Card {card_num}",
                    number=card_num,
                    arcana_type="Major" if card_num < 22 else "Minor",
                    suit="Cups" if 22 <= card_num < 36 else None,
                    meaning_upright=meanings["upright"],
                    meaning_reversed=meanings["reversed"],
                    orientation=orientation,
                )

                position = TarotPosition(
                    position_number=i + 1,
                    position_name=spread_info["positions"][i],
                    card=card,
                )
                positions.append(position)

            # Create spread
            spread = TarotSpread(
                spread_type=request.spread_type,
                spread_name=spread_info["name"],
                positions=positions,
                timestamp=request.timestamp or datetime.now(),
                question=request.question,
            )

            # Generate interpretation
            interpretation = self._generate_interpretation(spread, request)

            return TarotReadingResponse(
                success=True,
                spread=spread,
                interpretation=interpretation,
            )

        except Exception as e:
            return TarotReadingResponse(
                success=False,
                error=str(e),
            )

    def _generate_interpretation(self, spread: TarotSpread, request: TarotReadingRequest) -> str:
        """Generate interpretation of spread.
        
        Args:
            spread: TarotSpread
            request: TarotReadingRequest
            
        Returns:
            Interpretation text
        """
        lines = []
        lines.append(f"Tarot Reading - {spread.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"Spread: {spread.spread_name}")
        
        if request.question:
            lines.append(f"Question: {request.question}")
        
        lines.append("\nCards:")
        for pos in spread.positions:
            orientation_str = "↑" if pos.card.orientation == TarotOrientation.UPRIGHT else "↓"
            meaning = pos.card.meaning_upright if pos.card.orientation == TarotOrientation.UPRIGHT else pos.card.meaning_reversed
            lines.append(f"  {pos.position_number}. {pos.position_name}: {pos.card.name} {orientation_str}")
            lines.append(f"     → {meaning}")
        
        return "\n".join(lines)
