"""
Utility functions for the scientific calculator application.

This module provides helper functions for performing mathematical operations,
parsing expressions, and other utility functions used by the calculator.
"""

import math
import re
from typing import Union, Tuple, Dict, Any, Optional

def parse_expression(expression: str) -> str:
    """
    Clean and validate a mathematical expression.

    Args:
        expression: The raw mathematical expression string

    Returns:
        The cleaned expression string

    Raises:
        ValueError: If the expression contains invalid characters
    """
    # Remove whitespace and validate characters
    cleaned = expression.strip()

    # Check for invalid characters (anything not a number, operator, or supported function)
    valid_chars = r'^[0-9\+\-\*\/\^\(\)\.\,\s\%\!e]|sin|cos|tan|log|ln|abs|sqrt$'
    if not all(c.isspace() or re.match(valid_chars, c) for c in cleaned):
        raise ValueError("Expression contains invalid characters")

    return cleaned

def evaluate_expression(expression: str) -> Union[float, str]:
    """
    Safely evaluate a mathematical expression.

    This is a placeholder function. In a real implementation, you would use a proper
    expression parser and evaluator, not eval() which is unsafe for user input.

    Args:
        expression: The mathematical expression to evaluate

    Returns:
        The result of the calculation or an error message
    """
    try:
        # In a real implementation, replace this with a proper math expression parser
        # For now, this is just a placeholder to show the structure
        return "Expression evaluation not implemented yet"
    except Exception as e:
        return f"Error: {str(e)}"

def format_result(value: Union[float, int]) -> str:
    """
    Format a numerical result for display.

    Args:
        value: The numerical result to format

    Returns:
        Formatted string representation of the result
    """
    # Handle special cases
    if isinstance(value, str):
        return value

    # Format numbers to avoid unnecessary decimal places
    if value == int(value):
        return str(int(value))
    else:
        # Limit to 10 decimal places and remove trailing zeros
        formatted = f"{value:.10f}".rstrip('0').rstrip('.')
        return formatted
