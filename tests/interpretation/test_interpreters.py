"""Tests for interpretation modules."""

import pytest
from datetime import datetime
from app.engines.qimen.engine import QimenEngine
from app.engines.qimen import QimenReadingRequest
from app.engines.liuyao.engine import LiuyaoEngine
from app.engines.liuyao import LiuyaoReadingRequest
from app.engines.tarot.engine import TarotEngine
from app.engines.tarot import TarotReadingRequest, TarotSpreadType
from app.interpretation.qimen import QimenInterpreter
from app.interpretation.liuyao import LiuyaoInterpreter
from app.interpretation.tarot import TarotInterpreter
from app.interpretation.rune import RuneInterpreter
from app.interpretation.lenormand import LenormandInterpreter
from app.interpretation.astro_dice import AstroDiceInterpreter


class TestQimenInterpretation:
    """Test Qimen interpretation."""

    def test_qimen_interpreter_initialization(self):
        """Test Qimen interpreter initialization."""
        interp = QimenInterpreter()
        assert interp is not None
        assert len(interp.GATE_MEANINGS) == 8
        assert len(interp.STAR_MEANINGS) == 9

    def test_qimen_chart_interpretation(self):
        """Test Qimen chart interpretation."""
        engine = QimenEngine()
        interp = QimenInterpreter()
        
        request = QimenReadingRequest(question="Career success?")
        response = engine.generate_reading(request)
        
        if response.success:
            interpretation = interp.interpret(response.chart)
            assert "Qimen" in interpretation
            assert "Gate" in interpretation
            assert "Star" in interpretation


class TestLiuyaoInterpretation:
    """Test Liuyao interpretation."""

    def test_liuyao_interpreter_initialization(self):
        """Test Liuyao interpreter initialization."""
        interp = LiuyaoInterpreter()
        assert interp is not None

    def test_liuyao_reading_interpretation(self):
        """Test Liuyao reading interpretation."""
        engine = LiuyaoEngine()
        interp = LiuyaoInterpreter()
        
        request = LiuyaoReadingRequest(question="What is my path?")
        response = engine.generate_reading(request)
        
        if response.success:
            interpretation = interp.interpret(response.reading)
            assert "I Ching" in interpretation
            assert "Hexagram" in interpretation


class TestTarotInterpretation:
    """Test Tarot interpretation."""

    def test_tarot_interpreter_initialization(self):
        """Test Tarot interpreter initialization."""
        interp = TarotInterpreter()
        assert interp is not None

    def test_tarot_spread_interpretation(self):
        """Test Tarot spread interpretation."""
        engine = TarotEngine()
        interp = TarotInterpreter()
        
        request = TarotReadingRequest(
            spread_type=TarotSpreadType.THREE_CARD,
            question="Past, Present, Future?"
        )
        response = engine.generate_reading(request)
        
        if response.success:
            interpretation = interp.interpret(response.spread)
            assert "Tarot" in interpretation
            assert "Card Analysis" in interpretation


class TestRuneInterpretation:
    """Test Rune interpretation."""

    def test_rune_interpreter_initialization(self):
        """Test Rune interpreter initialization."""
        interp = RuneInterpreter()
        assert interp is not None

    def test_rune_reading_interpretation(self):
        """Test Rune reading interpretation."""
        from app.engines.rune.engine import RuneEngine
        from app.engines.rune import RuneReadingRequest
        
        engine = RuneEngine()
        interp = RuneInterpreter()
        
        request = RuneReadingRequest(spread_type="three")
        response = engine.generate_reading(request)
        
        if response.success:
            interpretation = interp.interpret(response.reading)
            assert "Rune" in interpretation
            assert "Runes Drawn" in interpretation


class TestLenormandInterpretation:
    """Test Lenormand interpretation."""

    def test_lenormand_interpreter_initialization(self):
        """Test Lenormand interpreter initialization."""
        interp = LenormandInterpreter()
        assert interp is not None

    def test_lenormand_reading_interpretation(self):
        """Test Lenormand reading interpretation."""
        from app.engines.lenormand.engine import LenormandEngine
        from app.engines.lenormand import LenormandReadingRequest
        
        engine = LenormandEngine()
        interp = LenormandInterpreter()
        
        request = LenormandReadingRequest(spread_type="three")
        response = engine.generate_reading(request)
        
        if response.success:
            interpretation = interp.interpret(response.reading)
            assert "Lenormand" in interpretation
            assert "Cards" in interpretation


class TestAstroDiceInterpretation:
    """Test Astro Dice interpretation."""

    def test_astro_dice_interpreter_initialization(self):
        """Test Astro Dice interpreter initialization."""
        interp = AstroDiceInterpreter()
        assert interp is not None
        assert len(interp.PLANETARY_THEMES) == 12

    def test_astro_dice_result_interpretation(self):
        """Test Astro Dice result interpretation."""
        from app.engines.astro_dice.engine import AstroDiceEngine
        from app.engines.astro_dice import AstroDiceReadingRequest
        
        engine = AstroDiceEngine()
        interp = AstroDiceInterpreter()
        
        request = AstroDiceReadingRequest(num_dice=3)
        response = engine.generate_reading(request)
        
        if response.success:
            interpretation = interp.interpret(response.result)
            assert "Astro Dice" in interpretation
            assert "Astrological" in interpretation
