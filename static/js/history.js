/**
 * History Management Module
 *
 * Handles conversation history storage, retrieval, and UI interactions.
 */

const HistoryManager = (function() {
    // Private variables
    let conversations = [];
    let currentConversationId = null;

    // DOM elements
    let historyContainer;
    let clearHistoryBtn;

    /**
     * Initialize the history manager
     */
    function init() {
        historyContainer = document.getElementById('history-container');
        clearHistoryBtn = document.getElementById('clear-history');

        // Load history from localStorage
        loadHistory();

        // Set up event listeners
        setupEventListeners();

        // Render the history UI
        renderHistory();
    }

    /**
     * Load conversation history from localStorage
     */
    function loadHistory() {
        const storedHistory = localStorage.getItem('chatHistory');
        if (storedHistory) {
            try {
                conversations = JSON.parse(storedHistory);
            } catch (e) {
                console.error('Error loading history:', e);
                conversations = [];
            }
        }
    }

    /**
     * Save history to localStorage
     */
    function saveHistory() {
        localStorage.setItem('chatHistory', JSON.stringify(conversations));
    }

    /**
     * Set up event listeners
     */
    function setupEventListeners() {
        if (clearHistoryBtn) {
            clearHistoryBtn.addEventListener('click', clearHistory);
        }

        // Delegate click events from history container
        if (historyContainer) {
            historyContainer.addEventListener('click', function(e) {
                const target = e.target.closest('.history-item');
                if (target) {
                    const conversationId = target.dataset.id;
                    if (conversationId) {
                        loadConversation(conversationId);
                    }
                }
            });
        }
    }

    /**
     * Render the history in the UI
     */
    function renderHistory() {
        if (!historyContainer) return;

        historyContainer.innerHTML = '';

        if (conversations.length === 0) {
            historyContainer.innerHTML = '<div class="no-history">No conversation history</div>';
            return;
        }

        conversations.forEach(conv => {
            const item = document.createElement('div');
            item.className = 'history-item';
            if (conv.id === currentConversationId) {
                item.className += ' active';
            }
            item.dataset.id = conv.id;

            // Get first message or use timestamp as title
            const title = conv.title ||
                          (conv.messages && conv.messages[0] ?
                           conv.messages[0].content.substring(0, 30) + '...' :
                           new Date(conv.timestamp).toLocaleString());

            item.innerHTML = `
                <div class="history-item-title">${title}</div>
                <div class="history-item-date">${new Date(conv.timestamp).toLocaleString()}</div>
            `;

            historyContainer.appendChild(item);
        });
    }

    /**
     * Create a new conversation
     */
    function createNewConversation() {
        const newConv = {
            id: generateId(),
            title: null,
            timestamp: Date.now(),
            messages: []
        };

        conversations.unshift(newConv);
        currentConversationId = newConv.id;
        saveHistory();
        renderHistory();

        return newConv.id;
    }

    /**
     * Add a message to the current conversation
     */
    function addMessage(message) {
        if (!currentConversationId) {
            currentConversationId = createNewConversation();
        }

        const conv = conversations.find(c => c.id === currentConversationId);
        if (conv) {
            if (!conv.messages) {
                conv.messages = [];
            }

            conv.messages.push(message);

            // If this is the first user message, use it as the title
            if (message.role === 'user' && conv.messages.length <= 2 && !conv.title) {
                conv.title = message.content.substring(0, 30) + (message.content.length > 30 ? '...' : '');
            }

            conv.timestamp = Date.now(); // Update timestamp
            saveHistory();
            renderHistory();
        }
    }

    /**
     * Load a specific conversation
     */
    function loadConversation(conversationId) {
        const conv = conversations.find(c => c.id === conversationId);
        if (conv) {
            currentConversationId = conversationId;
            renderHistory();

            // Dispatch event for chat UI to load this conversation
            const event = new CustomEvent('conversation-selected', {
                detail: { conversation: conv }
            });
            document.dispatchEvent(event);
        }
    }

    /**
     * Clear all history
     */
    function clearHistory() {
        if (confirm('Are you sure you want to clear all conversation history? This cannot be undone.')) {
            conversations = [];
            currentConversationId = null;
            saveHistory();
            renderHistory();

            // Dispatch event for chat UI to clear
            const event = new CustomEvent('history-cleared');
            document.dispatchEvent(event);
        }
    }

    /**
     * Generate a unique ID for conversations
     */
    function generateId() {
        return Date.now().toString(36) + Math.random().toString(36).substring(2);
    }

    /**
     * Get the current conversation ID
     */
    function getCurrentConversationId() {
        return currentConversationId;
    }

    // Public API
    return {
        init,
        addMessage,
        createNewConversation,
        loadConversation,
        clearHistory,
        getCurrentConversationId
    };
})();

// Initialize when the DOM is fully loaded
document.addEventListener('DOMContentLoaded', function() {
    HistoryManager.init();

    // Listen for new messages to add to history
    document.addEventListener('message-sent', function(e) {
        if (e.detail && e.detail.message) {
            HistoryManager.addMessage(e.detail.message);
        }
    });

    // Listen for new chat requests
    document.addEventListener('new-chat-requested', function() {
        HistoryManager.createNewConversation();
    });
});
