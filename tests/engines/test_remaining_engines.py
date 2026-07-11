"""Tests for remaining divination engines."""

import pytest
from datetime import datetime
from app.engines.meihua.engine import MeihuaEngine
from app.engines.meihua import MeihuaReadingRequest
from app.engines.rune.engine import RuneEngine
from app.engines.rune import RuneReadingRequest
from app.engines.lenormand.engine import LenormandEngine
from app.engines.lenormand import LenormandReadingRequest
from app.engines.astro_dice.engine import AstroDiceEngine
from app.engines.astro_dice import AstroDiceReadingRequest


class TestMeihuaEngine:
    """Test Meihua engine."""

    def test_meihua_initialization(self):
        """Test Meihua engine initialization."""
        engine = MeihuaEngine()
        assert engine is not None

    def test_meihua_time_method(self):
        """Test Meihua time-based method."""
        engine = MeihuaEngine()
        request = MeihuaReadingRequest(
            subject="Career opportunity",
            method="time",
        )
        response = engine.generate_reading(request)
        assert response.success
        assert response.reading is not None
        assert 1 <= response.reading.hexagram_number <= 64

    def test_meihua_number_method(self):
        """Test Meihua number-based method."""
        engine = MeihuaEngine()
        request = MeihuaReadingRequest(
            method="number",
            number=42,
        )
        response = engine.generate_reading(request)
        assert response.success
        assert response.reading is not None

    def test_meihua_transformation(self):
        """Test Meihua hexagram transformation."""
        engine = MeihuaEngine()
        request = MeihuaReadingRequest(method="time")
        response = engine.generate_reading(request)
        
        if response.reading.changing_line:
            assert response.reading.transformed_hexagram is not None


class TestRuneEngine:
    """Test Rune engine."""

    def test_rune_initialization(self):
        """Test Rune engine initialization."""
        engine = RuneEngine()
        assert len(engine.runes) == 24

    def test_rune_single_draw(self):
        """Test single rune draw."""
        engine = RuneEngine()
        request = RuneReadingRequest(
            spread_type="single",
            question="What guidance do I need?",
        )
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.reading.runes_drawn) == 1
        assert response.reading.runes_drawn[0] in engine.runes

    def test_rune_three_spread(self):
        """Test three rune spread."""
        engine = RuneEngine()
        request = RuneReadingRequest(spread_type="three")
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.reading.runes_drawn) == 3

    def test_rune_five_spread(self):
        """Test five rune spread."""
        engine = RuneEngine()
        request = RuneReadingRequest(spread_type="five")
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.reading.runes_drawn) == 5

    def test_rune_reversals(self):
        """Test rune reversals."""
        engine = RuneEngine()
        request = RuneReadingRequest(spread_type="three")
        response = engine.generate_reading(request)
        assert isinstance(response.reading.reversed_positions, list)


class TestLenormandEngine:
    """Test Lenormand engine."""

    def test_lenormand_initialization(self):
        """Test Lenormand engine initialization."""
        engine = LenormandEngine()
        assert len(engine.cards) == 36

    def test_lenormand_single_card(self):
        """Test single card draw."""
        engine = LenormandEngine()
        request = LenormandReadingRequest(
            spread_type="single",
            question="What should I focus on?",
        )
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.reading.cards_drawn) == 1

    def test_lenormand_three_card(self):
        """Test three card spread."""
        engine = LenormandEngine()
        request = LenormandReadingRequest(spread_type="three")
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.reading.cards_drawn) == 3

    def test_lenormand_nine_card(self):
        """Test nine card spread."""
        engine = LenormandEngine()
        request = LenormandReadingRequest(spread_type="nine")
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.reading.cards_drawn) == 9

    def test_lenormand_grand_tableau(self):
        """Test grand tableau (all 36 cards)."""
        engine = LenormandEngine()
        request = LenormandReadingRequest(spread_type="grand_tableau")
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.reading.cards_drawn) == 36


class TestAstroDiceEngine:
    """Test Astro Dice engine."""

    def test_astro_dice_initialization(self):
        """Test Astro Dice engine initialization."""
        engine = AstroDiceEngine()
        assert len(engine.positions) == 12

    def test_astro_dice_single_die(self):
        """Test single die roll."""
        engine = AstroDiceEngine()
        request = AstroDiceReadingRequest(
            question="What planetary energy governs this?",
            num_dice=1,
        )
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.result.rolls) == 1
        assert 1 <= response.result.rolls[0] <= 12

    def test_astro_dice_multiple_dice(self):
        """Test multiple dice rolls."""
        engine = AstroDiceEngine()
        request = AstroDiceReadingRequest(num_dice=3)
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.result.rolls) == 3
        assert len(response.result.positions) == 3

    def test_astro_dice_positions(self):
        """Test dice rolls convert to positions."""
        engine = AstroDiceEngine()
        request = AstroDiceReadingRequest(num_dice=3)
        response = engine.generate_reading(request)
        
        for position in response.result.positions:
            assert position in engine.positions or "Unknown" in position
