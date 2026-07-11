"""Lenormand card divination engine."""

from datetime import datetime
from typing import List
from app.core.randomizer import Randomizer
from app.engines.lenormand import (
    LenormandReading,
    LenormandReadingRequest,
    LenormandReadingResponse,
)


class LenormandEngine:
    """Lenormand card divination engine.
    
    36-card French Lenormand deck for precise, practical divination.
    """

    # 36 Lenormand cards
    CARDS = [
        "Rider",        # 1
        "Clover",       # 2
        "Ship",         # 3
        "House",        # 4
        "Tree",         # 5
        "Clouds",       # 6
        "Snake",        # 7
        "Coffin",       # 8
        "Bouquet",      # 9
        "Whip",         # 10
        "Whip",         # 11 (duplicate)
        "Rods",         # 12 (also called Whips)
        "Child",        # 13
        "Fox",          # 14
        "Bear",         # 15
        "Stars",        # 16
        "Stork",        # 17
        "Dog",          # 18
        "Tower",        # 19
        "Garden",       # 20
        "Mountain",     # 21
        "Crossroads",   # 22
        "Mice",         # 23
        "Heart",        # 24
        "Ring",         # 25
        "Book",         # 26
        "Letter",       # 27
        "Man",          # 28
        "Lily",         # 29
        "Sun",          # 30
        "Moon",         # 31
        "Key",          # 32
        "Fish",         # 33
        "Anchor",       # 34
        "Cross",        # 35
        "Crown",        # 36
    ]

    # Card meanings
    CARD_MEANINGS = {
        "Rider": "News, messages, movement, progress",
        "Clover": "Luck, happiness, positivity, hope",
        "Ship": "Travel, journey, change, transition",
        "House": "Home, family, foundation, stability",
        "Tree": "Health, growth, strength, vitality",
        "Clouds": "Confusion, obscurity, uncertainty, delay",
        "Snake": "Deception, complications, secrets, temptation",
        "Coffin": "Endings, closure, death, finality",
        "Bouquet": "Gifts, happiness, love, beauty",
        "Whip": "Tension, conflict, arguments, punishment",
        "Rods": "Strength, support, connection, ties",
        "Child": "Innocence, youth, new beginning, immaturity",
        "Fox": "Cunning, deceit, intelligence, strategy",
        "Bear": "Power, protection, authority, strength",
        "Stars": "Hope, guidance, clarity, inspiration",
        "Stork": "Change, movement, transition, bringing",
        "Dog": "Loyalty, friendship, faithfulness, trust",
        "Tower": "Authority, government, power, institution",
        "Garden": "Public matters, society, gathering, social",
        "Mountain": "Obstacle, challenge, difficulty, height",
        "Crossroads": "Choice, decision, options, crossroads",
        "Mice": "Loss, decay, damage, deterioration",
        "Heart": "Love, affection, passion, emotion",
        "Ring": "Commitment, contract, engagement, circle",
        "Book": "Secrets, knowledge, mystery, learning",
        "Letter": "Message, news, communication, document",
        "Man": "Man, male, person, self, focus",
        "Lily": "Peace, purity, harmony, calmness",
        "Sun": "Success, happiness, clarity, energy",
        "Moon": "Emotions, cycles, intuition, femininity",
        "Key": "Solution, success, answer, certainty",
        "Fish": "Money, trade, business, abundance",
        "Anchor": "Stability, hope, security, foundation",
        "Cross": "Burden, struggle, destiny, fate",
        "Crown": "Success, power, victory, achievement",
    }

    def __init__(self):
        """Initialize Lenormand engine."""
        self.randomizer = Randomizer()
        self.cards = self.CARDS

    def _draw_cards(self, count: int) -> List[str]:
        """Draw cards without replacement.
        
        Args:
            count: Number of cards to draw
            
        Returns:
            List of card names
        """
        count = min(count, len(self.cards))
        drawn_indices = self.randomizer.sample(list(range(len(self.cards))), k=count)
        return [self.cards[i] for i in drawn_indices]

    def generate_reading(self, request: LenormandReadingRequest) -> LenormandReadingResponse:
        """Generate a Lenormand card reading.
        
        Args:
            request: LenormandReadingRequest
            
        Returns:
            LenormandReadingResponse
        """
        try:
            # Determine number of cards based on spread type
            spread_configs = {
                "single": 1,
                "three": 3,
                "five": 5,
                "nine": 9,
                "grand_tableau": 36,  # All cards
            }

            count = spread_configs.get(request.spread_type, 3)

            # Draw cards
            cards_drawn = self._draw_cards(count)

            # Create reading
            reading = LenormandReading(
                timestamp=request.timestamp or datetime.now(),
                cards_drawn=cards_drawn,
                spread_type=request.spread_type,
                question=request.question,
            )

            # Generate interpretation
            interpretation = self._generate_interpretation(reading, request)
            reading.interpretation = interpretation

            return LenormandReadingResponse(
                success=True,
                reading=reading,
            )

        except Exception as e:
            return LenormandReadingResponse(
                success=False,
                error=str(e),
            )

    def _generate_interpretation(self, reading: LenormandReading, request: LenormandReadingRequest) -> str:
        """Generate interpretation of reading.
        
        Args:
            reading: LenormandReading
            request: LenormandReadingRequest
            
        Returns:
            Interpretation text
        """
        lines = []
        lines.append(f"Lenormand Reading - {reading.timestamp.strftime('%Y-%m-%d %H:%M')}")
        lines.append(f"Spread: {reading.spread_type}")
        
        if request.question:
            lines.append(f"Question: {request.question}")
        
        lines.append("\nCards:")
        for i, card in enumerate(reading.cards_drawn):
            meaning = self.CARD_MEANINGS.get(card, "Unknown meaning")
            lines.append(f"  {i + 1}. {card}: {meaning}")
        
        return "\n".join(lines)
