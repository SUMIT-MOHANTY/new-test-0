/**
 * History Management Module
 * Handles conversation history storage, retrieval, and management
 */
class HistoryManager {
  constructor() {
    this.conversations = [];
    this.currentConversationId = null;
    this.initialized = false;
  }

  /**
   * Initialize the history manager
   * @returns {Promise<void>}
   */
  async init() {
    if (this.initialized) return;

    try {
      await this.loadConversations();
      this.initialized = true;
      console.log('History manager initialized');
    } catch (error) {
      console.error('Failed to initialize history manager:', error);
    }
  }

  /**
   * Load conversations from the server
   * @returns {Promise<void>}
   */
  async loadConversations() {
    try {
      const response = await fetch('/api/conversations');
      if (!response.ok) {
        throw new Error(`Failed to load conversations: ${response.status}`);
      }

      const data = await response.json();
      this.conversations = data.conversations || [];

      // Set current conversation if not set and conversations exist
      if (!this.currentConversationId && this.conversations.length > 0) {
        this.currentConversationId = this.conversations[0].id;
      }

      this.renderConversationList();
      this.updateUI();
    } catch (error) {
      console.error('Error loading conversations:', error);
      // Show error in the UI
      document.getElementById('history-list').innerHTML =
        '<div class="alert alert-danger">Failed to load conversation history.</div>';
    }
  }

  /**
   * Create a new conversation
   * @returns {Promise<void>}
   */
  async createNewConversation() {
    try {
      const response = await fetch('/api/conversations', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          title: 'New Conversation',
          timestamp: new Date().toISOString()
        })
      });

      if (!response.ok) {
        throw new Error(`Failed to create conversation: ${response.status}`);
      }

      const newConversation = await response.json();
      this.conversations.unshift(newConversation);
      this.currentConversationId = newConversation.id;

      this.renderConversationList();
      this.updateUI();

      // Clear the chat interface for the new conversation
      document.dispatchEvent(new CustomEvent('conversation-changed', {
        detail: { conversationId: newConversation.id }
      }));

      return newConversation;
    } catch (error) {
      console.error('Error creating new conversation:', error);
      alert('Failed to create a new conversation. Please try again.');
    }
  }

  /**
   * Delete a conversation
   * @param {string} conversationId - ID of conversation to delete
   * @returns {Promise<void>}
   */
  async deleteConversation(conversationId) {
    try {
      const response = await fetch(`/api/conversations/${conversationId}`, {
        method: 'DELETE'
      });

      if (!response.ok) {
        throw new Error(`Failed to delete conversation: ${response.status}`);
      }

      // Remove from local array
      this.conversations = this.conversations.filter(conv => conv.id !== conversationId);

      // Update current conversation if needed
      if (this.currentConversationId === conversationId) {
        this.currentConversationId = this.conversations.length > 0 ? this.conversations[0].id : null;

        // Notify that conversation has changed
        document.dispatchEvent(new CustomEvent('conversation-changed', {
          detail: { conversationId: this.currentConversationId }
        }));
      }

      this.renderConversationList();
      this.updateUI();
    } catch (error) {
      console.error('Error deleting conversation:', error);
      alert('Failed to delete the conversation. Please try again.');
    }
  }

  /**
   * Switch to a specific conversation
   * @param {string} conversationId - ID of conversation to switch to
   * @returns {Promise<void>}
   */
  async switchConversation(conversationId) {
    if (conversationId === this.currentConversationId) return;

    try {
      const conversation = this.conversations.find(conv => conv.id === conversationId);
      if (!conversation) {
        throw new Error('Conversation not found');
      }

      this.currentConversationId = conversationId;

      // Notify that conversation has changed
      document.dispatchEvent(new CustomEvent('conversation-changed', {
        detail: { conversationId, conversation }
      }));

      this.updateUI();
    } catch (error) {
      console.error('Error switching conversation:', error);
    }
  }

  /**
   * Rename a conversation
   * @param {string} conversationId - ID of conversation to rename
   * @param {string} newTitle - New title for the conversation
   * @returns {Promise<void>}
   */
  async renameConversation(conversationId, newTitle) {
    if (!newTitle.trim()) {
      alert('Conversation title cannot be empty');
      return;
    }

    try {
      const response = await fetch(`/api/conversations/${conversationId}`, {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          title: newTitle
        })
      });

      if (!response.ok) {
        throw new Error(`Failed to rename conversation: ${response.status}`);
      }

      const updatedConversation = await response.json();

      // Update in local array
      const index = this.conversations.findIndex(conv => conv.id === conversationId);
      if (index !== -1) {
        this.conversations[index] = updatedConversation;
      }

      this.renderConversationList();
    } catch (error) {
      console.error('Error renaming conversation:', error);
      alert('Failed to rename the conversation. Please try again.');
    }
  }

  /**
   * Render the conversation list in the sidebar
   */
  renderConversationList() {
    const historyList = document.getElementById('history-list');
    if (!historyList) return;

    historyList.innerHTML = '';

    if (this.conversations.length === 0) {
      historyList.innerHTML = '<div class="no-history-message">No conversation history yet</div>';
      return;
    }

    this.conversations.forEach(conversation => {
      const listItem = document.createElement('div');
      listItem.className = `history-item ${conversation.id === this.currentConversationId ? 'active' : ''}`;
      listItem.dataset.id = conversation.id;

      // Format the date
      const date = new Date(conversation.timestamp);
      const formattedDate = `${date.toLocaleDateString()} ${date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}`;

      listItem.innerHTML = `
        <div class="history-item-content">
          <div class="history-item-title">${conversation.title || 'Untitled'}</div>
          <div class="history-item-date">${formattedDate}</div>
        </div>
        <div class="history-item-actions">
          <button class="btn btn-sm btn-edit" title="Rename conversation">
            <i class="fas fa-edit"></i>
          </button>
          <button class="btn btn-sm btn-delete" title="Delete conversation">
            <i class="fas fa-trash"></i>
          </button>
        </div>
      `;

      // Add event listeners
      listItem.querySelector('.history-item-content').addEventListener('click', () => {
        this.switchConversation(conversation.id);
      });

      listItem.querySelector('.btn-edit').addEventListener('click', (e) => {
        e.stopPropagation();
        const newTitle = prompt('Enter new conversation title:', conversation.title);
        if (newTitle !== null) {
          this.renameConversation(conversation.id, newTitle);
        }
      });

      listItem.querySelector('.btn-delete').addEventListener('click', (e) => {
        e.stopPropagation();
        if (confirm('Are you sure you want to delete this conversation?')) {
          this.deleteConversation(conversation.id);
        }
      });

      historyList.appendChild(listItem);
    });
  }

  /**
   * Update the UI based on current state
   */
  updateUI() {
    // Update active class on history items
    document.querySelectorAll('.history-item').forEach(item => {
      if (item.dataset.id === this.currentConversationId) {
        item.classList.add('active');
      } else {
        item.classList.remove('active');
      }
    });

    // Update new chat button state
    const newChatBtn = document.getElementById('new-chat-btn');
    if (newChatBtn) {
      newChatBtn.disabled = false;
    }
  }

  /**
   * Get the current conversation ID
   * @returns {string|null} Current conversation ID
   */
  getCurrentConversationId() {
    return this.currentConversationId;
  }

  /**
   * Add a message to the current conversation history
   * @param {Object} message - Message object to add to history
   * @returns {Promise<void>}
   */
  async addMessageToHistory(message) {
    if (!this.currentConversationId) {
      await this.createNewConversation();
    }

    try {
      // Update conversation timestamp
      const conversation = this.conversations.find(conv => conv.id === this.currentConversationId);
      if (conversation) {
        conversation.timestamp = new Date().toISOString();

        // Move this conversation to the top of the list
        this.conversations = [
          conversation,
          ...this.conversations.filter(conv => conv.id !== this.currentConversationId)
        ];

        this.renderConversationList();
      }
    } catch (error) {
      console.error('Error updating conversation history:', error);
    }
  }
}

// Create singleton instance
const historyManager = new HistoryManager();

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
  historyManager.init();

  // Setup new chat button
  const newChatBtn = document.getElementById('new-chat-btn');
  if (newChatBtn) {
    newChatBtn.addEventListener('click', () => {
      historyManager.createNewConversation();
    });
  }
});

// Export for global use
window.historyManager = historyManager;
