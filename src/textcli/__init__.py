"""Text CLI - пакет для обработки текстовых данных."""
__version__ = "0.1.0"
from .analyzers import TextAnalyzer
from .pipeline import TextProcessor

__all__ = [
    "__version__",
    "TextAnalyzer",
    "TextProcessor"
]