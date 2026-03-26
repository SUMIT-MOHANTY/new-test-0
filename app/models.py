"""
Database models for the scientific calculator
"""
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# Initialize SQLAlchemy
db = SQLAlchemy()

class CalculationHistory(db.Model):
    """Model to store calculation history"""
    __tablename__ = 'calculation_history'

    id = db.Column(db.Integer, primary_key=True)
    expression = db.Column(db.String(255), nullable=False)
    result = db.Column(db.String(255), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Calculation {self.expression} = {self.result}>'
