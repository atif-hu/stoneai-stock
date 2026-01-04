"""Helper utilities for the stock analysis system."""

import re
from typing import Optional


def extract_symbol_from_query(query: str) -> Optional[str]:
    """Extract stock symbol from user query.
    
    Args:
        query: User query string
    
    Returns:
        Stock symbol if found, None otherwise
    """
    if not query:
        return None
    
    # Common stock ticker pattern (1-5 uppercase letters)
    # Look for patterns like "AAPL", "TSLA", "MSFT", etc.
    pattern = r'\b([A-Z]{1,5})\b'
    matches = re.findall(pattern, query.upper())
    
    # Filter out common words that aren't stock symbols
    common_words = {'THE', 'FOR', 'AND', 'OR', 'NOT', 'WHAT', 'HOW', 
                    'WHEN', 'WHERE', 'WHY', 'GET', 'SHOW', 'ANALYZE',
                    'STOCK', 'NEWS', 'SENTIMENT', 'DATA', 'PRICE'}
    
    # Return first match that's not a common word
    for match in matches:
        if match not in common_words:
            # Additional check: stock symbols are typically 1-5 letters
            if 1 <= len(match) <= 5:
                return match
    
    return None

