"""Base interpretation framework for all divination systems."""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, List
from pydantic import BaseModel


class InterpretationRequest(BaseModel):
    """Base request for interpretation."""
    context: Dict[str, Any]
    question: Optional[str] = None
    detail_level: str = "medium"  # brief, medium, detailed


class InterpretationResponse(BaseModel):
    """Base response for interpretation."""
    summary: str
    detailed: Optional[str] = None
    keywords: List[str]
    advice: Optional[str] = None


class BaseInterpreter(ABC):
    """Abstract base class for all interpreters."""

    def __init__(self):
        """Initialize interpreter."""
        self.templates = {}
        self.keywords_db = {}

    @abstractmethod
    def interpret(self, request: InterpretationRequest) -> InterpretationResponse:
        """Generate interpretation.
        
        Args:
            request: InterpretationRequest
            
        Returns:
            InterpretationResponse
        """
        pass

    def _get_brief_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate brief interpretation.
        
        Args:
            context: Reading context
            
        Returns:
            Brief interpretation text
        """
        return "Brief interpretation placeholder."

    def _get_detailed_interpretation(self, context: Dict[str, Any]) -> str:
        """Generate detailed interpretation.
        
        Args:
            context: Reading context
            
        Returns:
            Detailed interpretation text
        """
        return "Detailed interpretation placeholder."

    def _extract_keywords(self, context: Dict[str, Any]) -> List[str]:
        """Extract keywords from context.
        
        Args:
            context: Reading context
            
        Returns:
            List of relevant keywords
        """
        return []

    def _generate_advice(self, context: Dict[str, Any]) -> str:
        """Generate actionable advice.
        
        Args:
            context: Reading context
            
        Returns:
            Advice text
        """
        return "Consider the reading and take action aligned with your values."
