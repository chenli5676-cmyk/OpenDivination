"""Base interpretation framework for all divination systems."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from datetime import datetime


class BaseInterpreter(ABC):
    """Base class for all divination system interpreters."""

    def __init__(self, language: str = "en"):
        """Initialize interpreter.
        
        Args:
            language: Language code ("en", "zh", etc.)
        """
        self.language = language
        self.templates = {}
        self._load_templates()

    @abstractmethod
    def _load_templates(self) -> None:
        """Load interpretation templates.
        
        Should be implemented by subclasses.
        """
        pass

    @abstractmethod
    def interpret(self, reading_data: Any) -> str:
        """Generate interpretation from reading data.
        
        Args:
            reading_data: Reading object (varies by system)
            
        Returns:
            Interpretation text
        """
        pass

    def format_section(self, title: str, content: str, indent: int = 0) -> str:
        """Format a section of interpretation.
        
        Args:
            title: Section title
            content: Section content
            indent: Indentation level
            
        Returns:
            Formatted section
        """
        indent_str = "  " * indent
        return f"{indent_str}## {title}\n{indent_str}{content}\n"

    def format_list(self, items: List[str], indent: int = 0) -> str:
        """Format a bulleted list.
        
        Args:
            items: List items
            indent: Indentation level
            
        Returns:
            Formatted list
        """
        indent_str = "  " * indent
        lines = [f"{indent_str}- {item}" for item in items]
        return "\n".join(lines) + "\n"

    def add_recommendation(self, text: str) -> str:
        """Add recommendation section.
        
        Args:
            text: Recommendation text
            
        Returns:
            Formatted recommendation
        """
        return f"\n💡 **Recommendation**: {text}\n"

    def add_warning(self, text: str) -> str:
        """Add warning section.
        
        Args:
            text: Warning text
            
        Returns:
            Formatted warning
        """
        return f"\n⚠️ **Note**: {text}\n"
