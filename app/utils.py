import math
import re

def tokenize_expression(expression):
    """
    Tokenize a mathematical expression into numbers, operators, and functions.
    """
    # Define regex pattern for tokens
    pattern = r'(\d+\.\d+|\d+|[+\-*/()^]|sin|cos|tan|sqrt|log|exp)'
    tokens = re.findall(pattern, expression)
    return tokens

def validate_expression(expression):
    """
    Validate a mathematical expression for syntax errors.
    """
    # Check for balanced parentheses
    parens = 0
    for char in expression:
        if char == '(':
            parens += 1
        elif char == ')':
            parens -= 1
        if parens < 0:
            return False, "Unbalanced parentheses"

    if parens != 0:
        return False, "Unbalanced parentheses"

    # Check for invalid characters
    valid_chars = set("0123456789.+-*/()^e ")
    valid_funcs = ["sin", "cos", "tan", "asin", "acos", "atan", "sqrt", "log", "log10", "exp"]

    # Replace valid functions with empty strings for checking
    temp_expr = expression
    for func in valid_funcs:
        temp_expr = temp_expr.replace(func, "")

    # Check if any invalid characters remain
    for char in temp_expr:
        if char not in valid_chars:
            return False, f"Invalid character: {char}"

    return True, "Valid expression"
