/**
 * Scientific Calculator
 * Core calculator functionality and API integration
 */

class Calculator {
  constructor() {
    // DOM elements
    this.previousOperationElement = document.getElementById('previous-operation');
    this.currentOperationElement = document.getElementById('current-operation');
    this.scientificFunctions = document.getElementById('scientific-functions');
    this.modeToggle = document.getElementById('calculator-mode-toggle');
    this.modeLabel = document.getElementById('calculator-mode-label');

    // Calculator state
    this.currentOperand = '0';
    this.previousOperand = '';
    this.operation = undefined;
    this.resetDisplay = false;
    this.memory = 0;
    this.scientificMode = false;
    this.lastResult = null;
    this.precision = 10; // Default precision

    // Initialize calculator
    this.initEventListeners();
    this.updateDisplay();
  }

  /**
   * Initialize all event listeners for calculator buttons
   */
  initEventListeners() {
    // Number buttons
    document.querySelectorAll('[data-number]').forEach(button => {
      button.addEventListener('click', () => this.appendNumber(button.dataset.number));
    });

    // Operator buttons
    document.querySelectorAll('[data-operator]').forEach(button => {
      button.addEventListener('click', () => this.chooseOperation(button.dataset.operator));
    });

    // Function buttons
    document.querySelectorAll('[data-function]').forEach(button => {
      button.addEventListener('click', () => this.executeFunction(button.dataset.function));
    });

    // Action buttons
    document.querySelectorAll('[data-action]').forEach(button => {
      button.addEventListener('click', () => this.executeAction(button.dataset.action));
    });

    // Mode toggle switch
    this.modeToggle.addEventListener('change', () => this.toggleScientificMode());
  }

  /**
   * Clear calculator state
   */
  clear() {
    this.currentOperand = '0';
    this.previousOperand = '';
    this.operation = undefined;
    this.updateDisplay();
  }

  /**
   * Delete the last character from current operand
   */
  delete() {
    if (this.currentOperand === '0' || this.resetDisplay) return;
    this.currentOperand = this.currentOperand.toString().slice(0, -1);
    if (this.currentOperand === '') this.currentOperand = '0';
    this.updateDisplay();
  }

  /**
   * Append a number to current operand
   * @param {string} number - The number to append
   */
  appendNumber(number) {
    // If we need to reset display after an operation
    if (this.resetDisplay) {
      this.currentOperand = '';
      this.resetDisplay = false;
    }

    // Prevent multiple decimals
    if (number === '.' && this.currentOperand.includes('.')) return;

    // Prevent leading zeros
    if (this.currentOperand === '0' && number !== '.') {
      this.currentOperand = number;
    } else {
      this.currentOperand += number;
    }

    this.updateDisplay();
  }

  /**
   * Choose an operation
   * @param {string} operation - The operator symbol (+, -, *, /)
   */
  chooseOperation(operation) {
    // If current operand is empty, just change the operation
    if (this.currentOperand === '') {
      if (this.previousOperand !== '') {
        this.operation = operation;
        this.updateDisplay();
      }
      return;
    }

    // If we already have a previous operand, perform calculation
    if (this.previousOperand !== '') {
      this.calculate();
    }

    // Set up for next calculation
    this.operation = operation;
    this.previousOperand = this.currentOperand;
    this.resetDisplay = true;
    this.updateDisplay();
  }

  /**
   * Execute a scientific function
   * @param {string} func - The function to execute
   */
  executeFunction(func) {
    const input = parseFloat(this.currentOperand);
    let result;

    switch(func) {
      case 'sin':
        result = Math.sin(input);
        break;
      case 'cos':
        result = Math.cos(input);
        break;
      case 'tan':
        result = Math.tan(input);
        break;
      case 'log':
        if (input <= 0) return this.showError('Invalid input for logarithm');
        result = Math.log10(input);
        break;
      case 'ln':
        if (input <= 0) return this.showError('Invalid input for natural logarithm');
        result = Math.log(input);
        break;
      case 'sqrt':
        if (input < 0) return this.showError('Cannot calculate square root of negative number');
        result = Math.sqrt(input);
        break;
      case 'pow2':
        result = Math.pow(input, 2);
        break;
      case 'pow':
        // For x^y we need another operand, so treat it as an operation
        this.chooseOperation('^');
        return;
      case 'pi':
        result = Math.PI;
        break;
      case 'e':
        result = Math.E;
        break;
      default:
        return;
    }

    this.previousOperand = `${func}(${this.currentOperand})`;
    this.currentOperand = result.toString();
    this.operation = undefined;
    this.resetDisplay = true;
    this.updateDisplay();

    // Save result to memory
    this.lastResult = result;
  }

  /**
   * Execute actions like equals, clear, etc.
   * @param {string} action - The action to perform
   */
  executeAction(action) {
    switch(action) {
      case 'clear':
        this.clear();
        break;
      case 'clear-entry':
        this.currentOperand = '0';
        this.updateDisplay();
        break;
      case 'backspace':
        this.delete();
        break;
      case 'equals':
        this.calculate();
        break;
      case 'decimal':
        this.appendNumber('.');
        break;
      case 'toggle-sign':
        this.toggleSign();
        break;
      case 'memory-clear':
        this.memory = 0;
        break;
      case 'memory-recall':
        if (this.memory !== null) {
          this.currentOperand = this.memory.toString();
          this.updateDisplay();
        }
        break;
      case 'memory-add':
        this.memory += parseFloat(this.currentOperand || '0');
        this.resetDisplay = true;
        break;
      case 'memory-subtract':
        this.memory -= parseFloat(this.currentOperand || '0');
        this.resetDisplay = true;
        break;
      default:
        return;
    }
  }

  /**
   * Toggle the sign of the current operand
   */
  toggleSign() {
    if (this.currentOperand === '0') return;
    this.currentOperand = (parseFloat(this.currentOperand) * -1).toString();
    this.updateDisplay();
  }

  /**
   * Toggle scientific mode
   */
  toggleScientificMode() {
    this.scientificMode = this.modeToggle.checked;

    if (this.scientificMode) {
      this.scientificFunctions.style.display = 'grid';
    } else {
      this.scientificFunctions.style.display = 'none';
    }
  }

  /**
   * Display an error message
   * @param {string} message - Error message to display
   */
  showError(message) {
    this.currentOperationElement.classList.add('error');
    this.currentOperand = message;
    this.updateDisplay();

    setTimeout(() => {
      this.currentOperationElement.classList.remove('error');
      this.clear();
    }, 2000);
  }

  /**
   * Perform calculation via API
   */
  async calculate() {
    if (this.currentOperand === '' || this.previousOperand === '') return;

    let expression;
    if (this.operation === '^') {
      expression = `${this.previousOperand}^${this.currentOperand}`;
    } else {
      expression = `${this.previousOperand}${this.operation}${this.currentOperand}`;
    }

    try {
      const response = await fetch('/api/calculate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          expression: expression,
          precision: this.precision
        }),
      });

      const data = await response.json();

      if (data.error) {
        this.showError(data.error);
      } else {
        this.previousOperand = expression;
        this.currentOperand = data.result.toString();
        this.operation = undefined;
        this.lastResult = parseFloat(data.result);
      }
    } catch (error) {
      this.showError('Network Error');
      console.error('Calculation API error:', error);
    }

    this.resetDisplay = true;
    this.updateDisplay();
  }

  /**
   * Update the calculator display
   */
  updateDisplay() {
    this.currentOperationElement.textContent = this.currentOperand;

    if (this.operation != null) {
      this.previousOperationElement.textContent = `${this.previousOperand} ${this.operation}`;
    } else {
      this.previousOperationElement.textContent = this.previousOperand;
    }
  }

  /**
   * Get the current result
   * @returns {number} Current result
   */
  getResult() {
    return this.lastResult;
  }
}

// Initialize calculator when DOM content is loaded
document.addEventListener('DOMContentLoaded', () => {
  window.calculator = new Calculator();
});
