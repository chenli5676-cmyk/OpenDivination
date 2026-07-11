"""Tests for interpretation modules."""

import pytest
from app.interpretation import (
    InterpretationRequest,
    QimenInterpreter,
    LiuyaoInterpreter,
    TarotInterpreter,
    RuneInterpreter,
    LenormandInterpreter,
    AstroDiceInterpreter,
)


class TestQimenInterpreter:
    """Test Qimen interpreter."""

    def test_qimen_interpretation(self):
        """Test Qimen interpretation generation."""
        interpreter = QimenInterpreter()
        request = InterpretationRequest(
            context={
                "used_gate": "休",
                "used_star": "蒲",
                "chart_type": "Yang",
            },
            detail_level="medium",
        )
        response = interpreter.interpret(request)
        assert response is not None
        assert response.summary
        assert response.keywords
        assert response.advice


class TestLiuyaoInterpreter:
    """Test Liuyao interpreter."""

    def test_liuyao_interpretation(self):
        """Test Liuyao interpretation generation."""
        interpreter = LiuyaoInterpreter()
        request = InterpretationRequest(
            context={
                "present_hexagram_number": 1,
                "changing_lines": [],
            },
            detail_level="medium",
        )
        response = interpreter.interpret(request)
        assert response is not None
        assert response.summary
        assert response.keywords

    def test_liuyao_with_changing_lines(self):
        """Test Liuyao interpretation with changing lines."""
        interpreter = LiuyaoInterpreter()
        request = InterpretationRequest(
            context={
                "present_hexagram_number": 1,
                "future_hexagram_number": 2,
                "changing_lines": [3],
            },
            detail_level="detailed",
        )
        response = interpreter.interpret(request)
        assert response is not None
        assert "transformation" in response.keywords or "change" in response.keywords


class TestTarotInterpreter:
    """Test Tarot interpreter."""

    def test_tarot_interpretation(self):
        """Test Tarot interpretation generation."""
        interpreter = TarotInterpreter()
        request = InterpretationRequest(
            context={
                "spread_type": "three_card",
                "cards": [
                    {"name": "The Fool", "meaning": "New beginnings", "orientation": "Upright"},
                    {"name": "The Magician", "meaning": "Manifestation", "orientation": "Upright"},
                    {"name": "The High Priestess", "meaning": "Intuition", "orientation": "Reversed"},
                ],
                "positions": ["Past", "Present", "Future"],
            },
            detail_level="medium",
        )
        response = interpreter.interpret(request)
        assert response is not None
        assert len(response.keywords) > 0


class TestRuneInterpreter:
    """Test Rune interpreter."""

    def test_rune_interpretation(self):
        """Test Rune interpretation generation."""
        interpreter = RuneInterpreter()
        request = InterpretationRequest(
            context={
                "runes": ["Fehu", "Uruz", "Thurisaz"],
                "reversed_positions": [2],
            },
            detail_level="medium",
        )
        response = interpreter.interpret(request)
        assert response is not None
        assert len(response.keywords) == 3
        assert "Uruz" in response.keywords


class TestLenormandInterpreter:
    """Test Lenormand interpreter."""

    def test_lenormand_interpretation(self):
        """Test Lenormand interpretation generation."""
        interpreter = LenormandInterpreter()
        request = InterpretationRequest(
            context={
                "spread_type": "three",
                "cards": ["Rider", "House", "Tree"],
            },
            detail_level="medium",
        )
        response = interpreter.interpret(request)
        assert response is not None
        assert len(response.keywords) == 3


class TestAstroDiceInterpreter:
    """Test Astro Dice interpreter."""

    def test_astro_dice_interpretation(self):
        """Test Astro Dice interpretation generation."""
        interpreter = AstroDiceInterpreter()
        request = InterpretationRequest(
            context={
                "rolls": [1, 6, 7],
                "positions": ["Sun", "Jupiter", "Saturn"],
            },
            detail_level="medium",
        )
        response = interpreter.interpret(request)
        assert response is not None
        assert len(response.keywords) == 3
        assert "Sun" in response.keywords
