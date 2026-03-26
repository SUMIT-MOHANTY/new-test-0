class Calculator:
    def __init__(self):
        self.history = []

    def add(self, x, y):
        """Add two numbers and store in history"""
        result = x + y
        self.history.append({"operation": "add", "num1": x, "num2": y, "result": result})
        return result

    def subtract(self, x, y):
        """Subtract y from x and store in history"""
        result = x - y
        self.history.append({"operation": "subtract", "num1": x, "num2": y, "result": result})
        return result

    def multiply(self, x, y):
        """Multiply two numbers and store in history"""
        result = x * y
        self.history.append({"operation": "multiply", "num1": x, "num2": y, "result": result})
        return result

    def divide(self, x, y):
        """Divide x by y and store in history"""
        if y == 0:
            raise ValueError("Cannot divide by zero")
        result = x / y
        self.history.append({"operation": "divide", "num1": x, "num2": y, "result": result})
        return result

    def get_history(self):
        """Return the calculation history"""
        return self.history

    def clear_history(self):
        """Clear the calculation history"""
        self.history = []
        return True
