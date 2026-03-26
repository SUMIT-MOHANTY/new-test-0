"""
Models for the scientific calculator application.

This module provides the data structures and functions for managing the calculator's
history in-memory.
"""

import uuid
from datetime import datetime
from typing import Dict, List, Union, Optional, Any

class HistoryManager:
    """Manages the calculator history in-memory."""

    def __init__(self):
        """Initialize an empty history list."""
        self._history: List[Dict[str, Any]] = []

    def add_entry(self, expression: str, result: Union[float, str]) -> Dict[str, Any]:
        """
        Add a new entry to the calculation history.

        Args:
            expression: The mathematical expression that was calculated
            result: The result of the calculation or an error message

        Returns:
            The created history entry
        """
        entry = {
            "id": str(uuid.uuid4()),
            "expression": expression,
            "result": result,
            "timestamp": datetime.now()
        }
        self._history.append(entry)
        return entry

    def get_all_entries(self) -> List[Dict[str, Any]]:
        """
        Return all history entries.

        Returns:
            A list of all history entries
        """
        return self._history

    def clear_history(self) -> bool:
        """
        Clear all history entries.

        Returns:
            True if the operation was successful
        """
        self._history = []
        return True

    def delete_entry(self, entry_id: str) -> bool:
        """
        Delete a specific history entry by ID.

        Args:
            entry_id: The unique identifier of the entry to delete

        Returns:
            True if the entry was found and deleted, False otherwise
        """
        initial_length = len(self._history)
        self._history = [entry for entry in self._history if entry["id"] != entry_id]
        return len(self._history) < initial_length

    def get_entry_by_id(self, entry_id: str) -> Optional[Dict[str, Any]]:
        """
        Get a specific history entry by ID.

        Args:
            entry_id: The unique identifier of the entry to retrieve

        Returns:
            The history entry if found, None otherwise
        """
        for entry in self._history:
            if entry["id"] == entry_id:
                return entry
        return None

# Global instance of the history manager
history_manager = HistoryManager()
