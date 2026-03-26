/**
 * Calculator Keyboard Support
 * Maps keyboard inputs to calculator functions
 */

class CalculatorKeyboard {
  constructor(calculator) {
    this.calculator = calculator;
    this.initKeyboardEvents();
  }

  /**
   * Initialize keyboard event listeners
   */
  initKeyboardEvents() {
    document.addEventListener('keydown', this.handleKeyDown.bind(this));
  }

  /**
   * Handle keydown events and map to calculator functions
   * @param {KeyboardEvent} event - Keyboard event
   */
  handleKeyDown(event) {
    // Prevent default browser actions for calculator keys
    if (this.isCalculatorKey(event.key)) {
      event.preventDefault();
    }

    // Handle number keys (0-9)
    if (/^[0-9]$/.test(event.key)) {
      this.calculator.appendNumber(event.key);
      this.animateButton(`[data-number="${event.key}"]`);
    }

    // Handle decimal point
    else if (event.key === '.') {
      this.calculator.appendNumber('.');
      this.animateButton('[data-action="decimal"]');
    }

    // Handle operators
    else if (['+', '-', '*', '/'].includes(event.key)) {
      this.calculator.chooseOperation(event.key);
      this.animateButton(`[data-operator="${event.key}"]`);
    }

    // Handle Enter or = for equals
    else if (event.key === 'Enter' || event.key === '=') {
      this.calculator.executeAction('equals');
      this.animateButton('[data-action="equals"]');
    }

    // Handle Escape key for clear
    else if (event.key === 'Escape') {
      this.calculator.executeAction('clear');
      this.animateButton('[data-action="clear"]');
    }

    // Handle Backspace key for delete
    else if (event.key === 'Backspace') {
      this.calculator.executeAction('backspace');
      this.animateButton('[data-action="backspace"]');
    }

    // Scientific functions
    this.handleScientificKeys(event);
  }

  /**
   * Handle keyboard shortcuts for scientific functions
   * @param {KeyboardEvent} event - Keyboard event
   */
  handleScientificKeys(event) {
    // Only process scientific keys if in scientific mode
    if (!this.calculator.scientificMode) return;

    // Map key combinations to scientific functions
    if (event.ctrlKey || event.metaKey) {
      switch (event.key.toLowerCase()) {
        case 's':
          this.calculator.executeFunction('sin');
          this.animateButton('[data-function="sin"]');
          break;
        case 'c':
          this.calculator.executeFunction('cos');
          this.animateButton('[data-function="cos"]');
          break;
        case 't':
          this.calculator.executeFunction('tan');
          this.animateButton('[data-function="tan"]');
          break;
        case 'l':
          this.calculator.executeFunction('log');
          this.animateButton('[data-function="log"]');
          break;
        case 'n':
          this.calculator.executeFunction('ln');
          this.animateButton('[data-function="ln"]');
          break;
        case 'r':
          this.calculator.executeFunction('sqrt');
          this.animateButton('[data-function="sqrt"]');
          break;
        case '2':
          this.calculator.executeFunction('pow2');
          this.animateButton('[data-function="pow2"]');
          break;
        case '^':
          this.calculator.executeFunction('pow');
          this.animateButton('[data-function="pow"]');
          break;
        case 'p':
          this.calculator.executeFunction('pi');
          this.animateButton('[data-function="pi"]');
          break;
        case 'e':
          this.calculator.executeFunction('e');
          this.animateButton('[data-function="e"]');
          break;
      }
    }
  }

  /**
   * Check if the key is a calculator-related key
   * @param {string} key - The key to check
   * @returns {boolean} True if the key is a calculator key
   */
  isCalculatorKey(key) {
    const calculatorKeys = [
      '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
      '+', '-', '*', '/', '=', 'Enter', 'Escape', 'Backspace', '.'
    ];
    return calculatorKeys.includes(key);
  }

  /**
   * Animate a button to provide visual feedback for keyboard input
   * @param {string} selector - CSS selector for the button
   */
  animateButton(selector) {
    const button = document.querySelector(selector);
    if (button) {
      button.classList.add('active');
      setTimeout(() => {
        button.classList.remove('active');
      }, 100);
    }
  }
}

// Initialize keyboard handler when DOM content is loaded
document.addEventListener('DOMContentLoaded', () => {
  // Wait for calculator to be initialized
  setTimeout(() => {
    if (window.calculator) {
      window.calculatorKeyboard = new CalculatorKeyboard(window.calculator);
    }
  }, 100);
});
