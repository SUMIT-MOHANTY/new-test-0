from flask import Blueprint, request, jsonify, render_template
import json
from app.calculator import Calculator

# Create a Blueprint for our calculator routes
calculator_bp = Blueprint('calculator', __name__)
calc = Calculator()

@calculator_bp.route('/')
def index():
    """Render the calculator web interface"""
    return render_template('index.html')

@calculator_bp.route('/api/calculate', methods=['POST'])
def calculate():
    """API endpoint to perform calculations"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({'error': 'Invalid request: No JSON data provided'}), 400

        num1 = data.get('num1')
        num2 = data.get('num2')
        operation = data.get('operation')

        # Validate inputs
        if num1 is None or num2 is None or operation is None:
            return jsonify({'error': 'Missing required parameters: num1, num2, or operation'}), 400

        # Convert string inputs to numbers
        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            return jsonify({'error': 'Invalid number format'}), 400

        # Perform the calculation based on operation
        if operation == 'add':
            result = calc.add(num1, num2)
        elif operation == 'subtract':
            result = calc.subtract(num1, num2)
        elif operation == 'multiply':
            result = calc.multiply(num1, num2)
        elif operation == 'divide':
            if num2 == 0:
                return jsonify({'error': 'Division by zero is not allowed'}), 400
            result = calc.divide(num1, num2)
        else:
            return jsonify({'error': f'Unsupported operation: {operation}'}), 400

        return jsonify({'result': result})

    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@calculator_bp.route('/api/history', methods=['GET'])
def get_history():
    """API endpoint to retrieve calculation history"""
    try:
        history = calc.get_history()
        return jsonify({'history': history})
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@calculator_bp.route('/api/clear_history', methods=['POST'])
def clear_history():
    """API endpoint to clear calculation history"""
    try:
        calc.clear_history()
        return jsonify({'message': 'History cleared successfully'})
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500
