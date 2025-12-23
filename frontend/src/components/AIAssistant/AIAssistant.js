import React, { useState } from 'react';
import styles from './AIAssistant.module.css';

const AIAssistant = () => {
  const [query, setQuery] = useState('');
  const [response, setResponse] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!query.trim()) return;

    setIsLoading(true);
    setError('');
    setResponse('');

    try {
      // In a real implementation, this would call the backend API
      // For now, we'll simulate a response
      await new Promise(resolve => setTimeout(resolve, 1000)); // Simulate network delay

      // Mock responses based on common queries
      let mockResponse = '';
      const queryLower = query.toLowerCase();

      if (queryLower.includes('physical ai') || queryLower.includes('embodiment')) {
        mockResponse = "Physical AI represents a paradigm shift where intelligence is embodied in physical systems, combining robotics, machine learning, and control theory to create systems that interact with the physical world. Key characteristics include embodiment, real-time operation, and multi-modal integration.";
      } else if (queryLower.includes('humanoid') || queryLower.includes('design')) {
        mockResponse = "Humanoid robots are designed with anthropomorphic principles to operate effectively in human environments. They feature careful attention to degrees of freedom, structural framework, and safety considerations. Modern designs employ modular approaches for maintenance and customization.";
      } else if (queryLower.includes('sensor') || queryLower.includes('actuator')) {
        mockResponse = "Sensors and actuators form the interface between the robot and its environment. Sensors provide perception capabilities (vision, touch, proprioception), while actuators enable physical interaction and movement. Proper selection and integration are crucial for robot performance.";
      } else {
        mockResponse = "Based on the textbook content, Physical AI and Humanoid Robotics encompass a wide range of topics from mechanical design to AI algorithms. For specific details, I recommend reviewing the relevant chapters in the textbook.";
      }

      setResponse(mockResponse);
    } catch (err) {
      setError('Failed to get response from AI assistant. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={styles.aiAssistant}>
      <div className={styles.header}>
        <h3>AI Assistant</h3>
        <p>Ask questions about the textbook content</p>
      </div>

      <form onSubmit={handleSubmit} className={styles.queryForm}>
        <div className={styles.inputGroup}>
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Ask a question about Physical AI or Humanoid Robotics..."
            className={styles.queryInput}
          />
          <button type="submit" disabled={isLoading} className={styles.submitButton}>
            {isLoading ? 'Asking...' : 'Ask'}
          </button>
        </div>
      </form>

      {(response || error) && (
        <div className={`${styles.responseContainer} ${error ? styles.error : ''}`}>
          {error ? (
            <div className={styles.errorMsg}>{error}</div>
          ) : (
            <div className={styles.response}>
              <div className={styles.responseContent}>{response}</div>
            </div>
          )}
        </div>
      )}

      <div className={styles.info}>
        <small>The AI assistant provides answers based on textbook content only.</small>
      </div>
    </div>
  );
};

export default AIAssistant;