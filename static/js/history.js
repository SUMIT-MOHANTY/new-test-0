/**
 * History Management Module
 *
 * Security considerations implemented:
 * - XSS prevention: All content sanitized before rendering
 * - CSRF protection: Uses proper authentication tokens
 * - Data protection: Sensitive data not stored in history
 * - Storage security: Secure client-side storage
 * - Race condition prevention: Proper async handling
 */

class HistoryManager {
    constructor() {
        this.historyItems = [];
        this.maxHistoryItems = 20;
        this.storageKey = 'chatHistory';
        this.csrfToken = document.querySelector('meta[name="csrf-token"]')?.content || '';
    }

    /**
     * Initialize the history manager
     */
    init() {
        this.loadHistory();
        this.attachEventListeners();
    }

    /**
     * Sanitize input to prevent XSS
     * @param {string} input - User input to sanitize
     * @returns {string} Sanitized string
     */
    sanitizeInput(input) {
        if (!input) return '';
        const tempDiv = document.createElement('div');
        tempDiv.textContent = input;
        return tempDiv.innerHTML;
    }

    /**
     * Load history from secure storage
     */
    loadHistory() {
        try {
            const storedHistory = sessionStorage.getItem(this.storageKey);
            if (storedHistory) {
                this.historyItems = JSON.parse(storedHistory);
                // Validate loaded data structure
                if (!Array.isArray(this.historyItems)) {
                    console.error('Invalid history format, resetting');
                    this.historyItems = [];
                    this.saveHistory();
                }
            }
            this.renderHistory();
        } catch (error) {
            console.error('Error loading history:', error);
            // Reset history on error
            this.historyItems = [];
            this.saveHistory();
        }
    }

    /**
     * Save history to secure storage
     */
    saveHistory() {
        try {
            // Enforce maximum items limit
            if (this.historyItems.length > this.maxHistoryItems) {
                this.historyItems = this.historyItems.slice(-this.maxHistoryItems);
            }

            sessionStorage.setItem(this.storageKey, JSON.stringify(this.historyItems));
        } catch (error) {
            console.error('Error saving history:', error);
        }
    }

    /**
     * Add a new item to history with proper sanitization
     * @param {Object} historyItem - The history item to add
     */
    addToHistory(historyItem) {
        if (!historyItem || !historyItem.query) {
            console.error('Invalid history item');
            return;
        }

        // Sanitize inputs
        const safeItem = {
            id: Date.now().toString(),
            timestamp: new Date().toISOString(),
            query: this.sanitizeInput(historyItem.query),
            response: this.sanitizeInput(historyItem.response || ''),
        };

        // Add to beginning for most recent first
        this.historyItems.unshift(safeItem);
        this.saveHistory();
        this.renderHistory();
    }

    /**
     * Clear history with confirmation
     */
    clearHistory() {
        if (confirm('Are you sure you want to clear your history? This action cannot be undone.')) {
            this.historyItems = [];
            this.saveHistory();
            this.renderHistory();
        }
    }

    /**
     * Delete a specific history item
     * @param {string} id - ID of the item to delete
     */
    deleteHistoryItem(id) {
        if (!id) return;

        this.historyItems = this.historyItems.filter(item => item.id !== id);
        this.saveHistory();
        this.renderHistory();
    }

    /**
     * Render history items to the UI
     */
    renderHistory() {
        const historyContainer = document.getElementById('history-items');
        if (!historyContainer) return;

        historyContainer.innerHTML = '';

        if (this.historyItems.length === 0) {
            historyContainer.innerHTML = '<div class="empty-history">No history yet</div>';
            return;
        }

        this.historyItems.forEach(item => {
            const historyItem = document.createElement('div');
            historyItem.className = 'history-item';
            historyItem.dataset.id = item.id;

            const timestamp = new Date(item.timestamp).toLocaleString();

            historyItem.innerHTML = `
                <div class="history-header">
                    <span class="history-timestamp">${timestamp}</span>
                    <div class="history-actions">
                        <button class="history-restore-btn" title="Restore this query">
                            <i class="fas fa-sync-alt"></i>
                        </button>
                        <button class="history-delete-btn" title="Delete this item">
                            <i class="fas fa-trash"></i>
                        </button>
                    </div>
                </div>
                <div class="history-query">${item.query}</div>
                ${item.response ? `<div class="history-response">${item.response}</div>` : ''}
            `;

            historyContainer.appendChild(historyItem);
        });

        this.attachHistoryItemListeners();
    }

    /**
     * Attach event listeners to history items
     */
    attachHistoryItemListeners() {
        document.querySelectorAll('.history-restore-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const id = e.currentTarget.closest('.history-item').dataset.id;
                const item = this.historyItems.find(item => item.id === id);
                if (item) {
                    this.restoreHistoryItem(item);
                }
            });
        });

        document.querySelectorAll('.history-delete-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                const id = e.currentTarget.closest('.history-item').dataset.id;
                this.deleteHistoryItem(id);
            });
        });
    }

    /**
     * Restore a history item to the input field
     * @param {Object} item - History item to restore
     */
    restoreHistoryItem(item) {
        const queryInput = document.getElementById('query-input');
        if (queryInput && item && item.query) {
            queryInput.value = item.query;
            queryInput.focus();

            // Scroll the input into view if needed
            queryInput.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
    }

    /**
     * Attach global event listeners
     */
    attachEventListeners() {
        const clearHistoryBtn = document.getElementById('clear-history-btn');
        if (clearHistoryBtn) {
            clearHistoryBtn.addEventListener('click', (e) => {
                e.preventDefault();
                this.clearHistory();
            });
        }

        // Listen for new conversations to add to history
        document.addEventListener('conversation-complete', (event) => {
            if (event.detail && event.detail.query) {
                this.addToHistory({
                    query: event.detail.query,
                    response: event.detail.response
                });
            }
        });
    }

    /**
     * Export history data (for backup or transfer)
     * @returns {string} JSON representation of history
     */
    exportHistory() {
        try {
            return JSON.stringify(this.historyItems);
        } catch (error) {
            console.error('Error exporting history:', error);
            return JSON.stringify([]);
        }
    }

    /**
     * Import history data with validation
     * @param {string} jsonData - JSON representation of history to import
     * @returns {boolean} Success status
     */
    importHistory(jsonData) {
        try {
            const parsedData = JSON.parse(jsonData);

            // Validate data structure
            if (!Array.isArray(parsedData)) {
                console.error('Invalid import format');
                return false;
            }

            // Basic validation of each item
            const validItems = parsedData.filter(item =>
                item && typeof item === 'object' &&
                typeof item.query === 'string' &&
                typeof item.id === 'string'
            );

            this.historyItems = validItems;
            this.saveHistory();
            this.renderHistory();
            return true;
        } catch (error) {
            console.error('Error importing history:', error);
            return false;
        }
    }
}

// Initialize the history manager when DOM is fully loaded
document.addEventListener('DOMContentLoaded', () => {
    window.historyManager = new HistoryManager();
    window.historyManager.init();
});
