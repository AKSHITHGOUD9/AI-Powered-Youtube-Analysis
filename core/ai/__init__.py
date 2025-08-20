"""
AI module for the YouTube Data Engineering Analysis platform.
Provides AI-powered data processing and analysis capabilities.
"""

# Import core AI components
from .processor import AIDataProcessor, create_ai_processor
from .query_engine import NLQueryEngine, create_query_engine

# Export public interface
__all__ = [
    "AIDataProcessor", 
    "create_ai_processor",
    "NLQueryEngine", 
    "create_query_engine"
]
