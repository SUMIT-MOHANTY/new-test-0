from flask import Blueprint, render_template, request, jsonify
import math
import re

calculator_bp = Blueprint('calculator', __name__)

@calculator_bp.route('/')
def index():
    """Render the main calculator page."""
    return render_template('index.html')

@calculator_bp.route('/api/calculate', methods=['POST'])
def calculate():
    """API endpoint to handle calculation requests."""
    try:
        data = request.get_json()

        if not data or 'expression' not in data:
            return jsonify({'error': 'Invalid input: expression required'}), 400

        expression = data['expression']

        # Security: Validate input to prevent code execution
        if not is_valid_expression(expression):
            return jsonify({'error': 'Invalid expression'}), 400

        # Replace mathematical function names with their Python equivalents
        expression = sanitize_expression(expression)

        # Evaluate the expression
        result = eval(expression)

        return jsonify({
            'expression': data['expression'],
            'result': result
        })
    except (SyntaxError, ValueError, ZeroDivisionError, TypeError) as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'An unexpected error occurred'}), 500

@calculator_bp.route('/api/history', methods=['GET'])
def get_history():
    """API endpoint to fetch calculation history."""
    # This would typically fetch from a database
    # For now, return a sample history
    history = [
        {'expression': '2+2', 'result': 4},
        {'expression': '10*5', 'result': 50},
        {'expression': 'sin(30)', 'result': 0.5}
    ]
    return jsonify(history)

def is_valid_expression(expr):
    """
    Validates that the expression contains only allowed characters and functions.
    """
    # Allow digits, operators, parentheses, decimals, and common math functions
    allowed_pattern = r'^[0-9+\-*/().,' +
                     r'sin|cos|tan|sqrt|log|ln|exp|abs|pow|round' +
                     r']+$'
    return bool(re.match(allowed_pattern, expr))

def sanitize_expression(expr):
    """
    Replace mathematical function names with their Python equivalents.
    """
    replacements = {
        'sin': 'math.sin',
        'cos': 'math.cos',
        'tan': 'math.tan',
        'sqrt': 'math.sqrt',
        'log': 'math.log10',
        'ln': 'math.log',
        'exp': 'math.exp',
        'abs': 'abs',
        'pow': 'math.pow'
    }

    for func, replacement in replacements.items():
        pattern = r'(?<![a-zA-Z0-9_])' + func + r'\('
        expr = re.sub(pattern, replacement + '(', expr)

    return expr
