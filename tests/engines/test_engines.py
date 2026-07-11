"""Tests for divination engines."""

import pytest
from datetime import datetime
from app.engines.qimen.engine import QimenEngine
from app.engines.qimen import QimenReadingRequest
from app.engines.liuyao.engine import LiuyaoEngine
from app.engines.liuyao import LiuyaoReadingRequest
from app.engines.tarot.engine import TarotEngine
from app.engines.tarot import TarotReadingRequest, TarotSpreadType


class TestQimenEngine:
    """Test Qimen engine."""

    def test_qimen_initialization(self):
        """Test Qimen engine initialization."""
        engine = QimenEngine()
        assert engine is not None
        assert len(engine.GATES) == 8
        assert len(engine.STARS) == 9

    def test_qimen_reading_generation(self):
        """Test Qimen reading generation."""
        engine = QimenEngine()
        request = QimenReadingRequest(
            question="Should I start a new business?",
            chart_type="Yang",
        )
        response = engine.generate_reading(request)
        assert response.success
        assert response.chart is not None
        assert response.chart.used_gate in engine.GATES
        assert response.chart.used_star in engine.STARS

    def test_qimen_chart_structure(self):
        """Test Qimen chart structure."""
        engine = QimenEngine()
        request = QimenReadingRequest()
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.chart.palaces) > 0
        assert response.chart.central_palace is not None


class TestLiuyaoEngine:
    """Test Liuyao engine."""

    def test_liuyao_initialization(self):
        """Test Liuyao engine initialization."""
        engine = LiuyaoEngine()
        assert engine is not None

    def test_liuyao_coin_method(self):
        """Test Liuyao coin method."""
        engine = LiuyaoEngine()
        lines, changing = engine._generate_six_lines(method="coin")
        assert len(lines) == 6
        assert isinstance(changing, list)

    def test_liuyao_yarrow_method(self):
        """Test Liuyao yarrow method."""
        engine = LiuyaoEngine()
        lines, changing = engine._generate_six_lines(method="yarrow")
        assert len(lines) == 6

    def test_liuyao_reading_generation(self):
        """Test Liuyao reading generation."""
        engine = LiuyaoEngine()
        request = LiuyaoReadingRequest(
            question="What is my fortune?",
            method="coin",
        )
        response = engine.generate_reading(request)
        assert response.success
        assert response.reading is not None
        assert 1 <= response.reading.present_hexagram.hexagram_number <= 64

    def test_liuyao_hexagram_transformation(self):
        """Test Liuyao hexagram transformation with changing lines."""
        engine = LiuyaoEngine()
        request = LiuyaoReadingRequest(method="coin")
        response = engine.generate_reading(request)
        
        if response.reading.changing_lines:
            assert response.reading.future_hexagram is not None
            assert response.reading.future_hexagram.hexagram_number != response.reading.present_hexagram.hexagram_number


class TestTarotEngine:
    """Test Tarot engine."""

    def test_tarot_initialization(self):
        """Test Tarot engine initialization."""
        engine = TarotEngine()
        assert engine is not None

    def test_tarot_single_card_spread(self):
        """Test single card tarot spread."""
        engine = TarotEngine()
        request = TarotReadingRequest(
            spread_type=TarotSpreadType.SINGLE_CARD,
            question="What do I need to know?",
        )
        response = engine.generate_reading(request)
        assert response.success
        assert response.spread is not None
        assert len(response.spread.positions) == 1

    def test_tarot_three_card_spread(self):
        """Test three card tarot spread."""
        engine = TarotEngine()
        request = TarotReadingRequest(
            spread_type=TarotSpreadType.THREE_CARD,
            question="What was, is, and will be?",
        )
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.spread.positions) == 3
        assert response.spread.positions[0].position_name == "Past"
        assert response.spread.positions[1].position_name == "Present"
        assert response.spread.positions[2].position_name == "Future"

    def test_tarot_celtic_cross_spread(self):
        """Test Celtic Cross tarot spread."""
        engine = TarotEngine()
        request = TarotReadingRequest(
            spread_type=TarotSpreadType.CELTIC_CROSS,
        )
        response = engine.generate_reading(request)
        assert response.success
        assert len(response.spread.positions) == 10

    def test_tarot_card_orientations(self):
        """Test tarot card orientations."""
        engine = TarotEngine()
        request = TarotReadingRequest(spread_type=TarotSpreadType.THREE_CARD)
        response = engine.generate_reading(request)
        
        for position in response.spread.positions:
            assert position.card.orientation is not None
            assert position.card.meaning_upright is not None
            assert position.card.meaning_reversed is not None
