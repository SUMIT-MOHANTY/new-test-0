from flask import Blueprint, request, jsonify
from app.calculator import Calculator

# Create a Blueprint for advanced calculator operations
advanced_bp = Blueprint('advanced', __name__, url_prefix='/api/advanced')
calc = Calculator()

@advanced_bp.route('/square', methods=['POST'])
def square():
    """Calculate the square of a number"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'Invalid request: No JSON data provided'}), 400

        num = data.get('num')

        # Validate input
        if num is None:
            return jsonify({'error': 'Missing required parameter: num'}), 400

        # Convert string input to number
        try:
            num = float(num)
        except ValueError:
            return jsonify({'error': 'Invalid number format'}), 400

        # Calculate square
        result = num * num

        return jsonify({'result': result})

    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@advanced_bp.route('/sqrt', methods=['POST'])
def square_root():
    """Calculate the square root of a number"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'Invalid request: No JSON data provided'}), 400

        num = data.get('num')

        # Validate input
        if num is None:
            return jsonify({'error': 'Missing required parameter: num'}), 400

        # Convert string input to number
        try:
            num = float(num)
        except ValueError:
            return jsonify({'error': 'Invalid number format'}), 400

        # Check for negative numbers
        if num < 0:
            return jsonify({'error': 'Cannot calculate square root of a negative number'}), 400

        # Calculate square root
        import math
        result = math.sqrt(num)

        return jsonify({'result': result})

    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@advanced_bp.route('/power', methods=['POST'])
def power():
    """Calculate x raised to the power of y"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'Invalid request: No JSON data provided'}), 400

        base = data.get('base')
        exponent = data.get('exponent')

        # Validate inputs
        if base is None or exponent is None:
            return jsonify({'error': 'Missing required parameters: base or exponent'}), 400

        # Convert string inputs to numbers
        try:
            base = float(base)
            exponent = float(exponent)
        except ValueError:
            return jsonify({'error': 'Invalid number format'}), 400

        # Calculate power
        result = base ** exponent

        return jsonify({'result': result})

    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500
