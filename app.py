"""
Smart Study Assistant - RAG-Enhanced AI System
A study assistant that retrieves relevant information from study materials
before generating responses, providing accurate and contextual help.
"""

import os
import json
import logging
from datetime import datetime
from typing import List, Dict, Tuple
import re

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/study_assistant.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class DocumentRetriever:
    """Handles document storage and retrieval for RAG"""
    
    def __init__(self, documents_path: str = "knowledge_base"):
        self.documents_path = documents_path
        self.documents = []
        self.load_documents()
    
    def load_documents(self):
        """Load all documents from the knowledge base"""
        if not os.path.exists(self.documents_path):
            os.makedirs(self.documents_path)
            logger.info(f"Created knowledge base directory: {self.documents_path}")
            return
        
        for filename in os.listdir(self.documents_path):
            if filename.endswith('.txt'):
                filepath = os.path.join(self.documents_path, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        self.documents.append({
                            'filename': filename,
                            'content': content,
                            'topic': filename.replace('.txt', '').replace('_', ' ')
                        })
                    logger.info(f"Loaded document: {filename}")
                except Exception as e:
                    logger.error(f"Error loading {filename}: {str(e)}")
        
        logger.info(f"Total documents loaded: {len(self.documents)}")
    
    def retrieve_relevant_context(self, query: str, top_k: int = 2) -> List[Dict]:
        """
        Retrieve most relevant documents based on keyword matching
        This is a simple retrieval method - could be enhanced with embeddings
        """
        if not self.documents:
            logger.warning("No documents in knowledge base")
            return []
        
        # Simple keyword-based scoring
        query_words = set(query.lower().split())
        scored_docs = []
        
        for doc in self.documents:
            content_words = set(doc['content'].lower().split())
            # Calculate overlap score
            overlap = len(query_words.intersection(content_words))
            if overlap > 0:
                scored_docs.append((doc, overlap))
        
        # Sort by score and return top_k
        scored_docs.sort(key=lambda x: x[1], reverse=True)
        relevant_docs = [doc for doc, score in scored_docs[:top_k]]
        
        logger.info(f"Retrieved {len(relevant_docs)} relevant documents for query")
        return relevant_docs


class ConfidenceScorer:
    """Evaluates confidence in AI responses"""
    
    @staticmethod
    def calculate_confidence(response: str, context_used: bool, context_relevance: int) -> Tuple[float, str]:
        """
        Calculate confidence score based on multiple factors
        Returns: (confidence_score, reasoning)
        """
        confidence = 0.5  # Base confidence
        reasons = []
        
        # Factor 1: Context availability
        if context_used:
            confidence += 0.2
            reasons.append("relevant context found")
        else:
            confidence -= 0.1
            reasons.append("no context available")
        
        # Factor 2: Context relevance
        if context_relevance > 1:
            confidence += 0.2
            reasons.append("multiple relevant sources")
        elif context_relevance == 1:
            confidence += 0.1
            reasons.append("one relevant source")
        
        # Factor 3: Response length (reasonable responses are more confident)
        if 50 < len(response) < 1000:
            confidence += 0.1
            reasons.append("detailed response")
        
        # Clamp between 0 and 1
        confidence = max(0.0, min(1.0, confidence))
        
        reasoning = ", ".join(reasons)
        logger.info(f"Confidence score: {confidence:.2f} ({reasoning})")
        
        return confidence, reasoning


class Guardrails:
    """Safety and quality checks for AI responses"""
    
    @staticmethod
    def check_response_safety(query: str, response: str) -> Tuple[bool, str]:
        """
        Check if response is safe and appropriate
        Returns: (is_safe, reason)
        """
        # Check for harmful content patterns
        harmful_patterns = [
            r'\b(hack|exploit|cheat|plagiarize)\b',
            r'\b(illegal|unethical)\b'
        ]
        
        query_lower = query.lower()
        for pattern in harmful_patterns:
            if re.search(pattern, query_lower):
                logger.warning(f"Potentially harmful query detected: {query}")
                return False, "Query contains potentially harmful intent"
        
        # Check response length (too short might be unhelpful)
        if len(response.strip()) < 20:
            logger.warning("Response too short")
            return False, "Response insufficient"
        
        logger.info("Response passed safety checks")
        return True, "Safe"
    
    @staticmethod
    def validate_educational_intent(query: str) -> bool:
        """Ensure query is education-focused"""
        educational_keywords = [
            'explain', 'how', 'what', 'why', 'learn', 'understand',
            'help', 'study', 'teach', 'describe', 'define'
        ]
        
        query_lower = query.lower()
        is_educational = any(keyword in query_lower for keyword in educational_keywords)
        
        if not is_educational:
            logger.info("Query may not be educational in nature")
        
        return is_educational


class StudyAssistant:
    """Main RAG-enhanced study assistant"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.environ.get('ANTHROPIC_API_KEY')
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not found. Please set it in environment or pass it directly.")
        
        self.retriever = DocumentRetriever()
        self.confidence_scorer = ConfidenceScorer()
        self.guardrails = Guardrails()
        self.conversation_history = []
        
        logger.info("Study Assistant initialized successfully")
    
    def process_query(self, query: str, use_rag: bool = True) -> Dict:
        """
        Process a study query with RAG enhancement
        
        Args:
            query: User's question
            use_rag: Whether to use retrieval-augmented generation
            
        Returns:
            Dict containing response, confidence, and metadata
        """
        logger.info(f"Processing query: {query}")
        
        # Guardrails check
        if not self.guardrails.validate_educational_intent(query):
            logger.warning("Query may not be educational")
        
        # Retrieve relevant context
        relevant_docs = []
        context_text = ""
        
        if use_rag:
            relevant_docs = self.retriever.retrieve_relevant_context(query)
            if relevant_docs:
                context_text = "\n\n".join([
                    f"[Source: {doc['filename']}]\n{doc['content']}"
                    for doc in relevant_docs
                ])
                logger.info(f"Using {len(relevant_docs)} documents as context")
        
        # Generate response (simulated - would use Anthropic API in production)
        response = self._generate_response(query, context_text)
        
        # Safety check
        is_safe, safety_reason = self.guardrails.check_response_safety(query, response)
        if not is_safe:
            logger.error(f"Response failed safety check: {safety_reason}")
            response = "I cannot provide a response to that query. Please ask an educational question."
        
        # Calculate confidence
        confidence, confidence_reasoning = self.confidence_scorer.calculate_confidence(
            response,
            context_used=len(relevant_docs) > 0,
            context_relevance=len(relevant_docs)
        )
        
        # Log interaction
        interaction = {
            'timestamp': datetime.now().isoformat(),
            'query': query,
            'response': response,
            'confidence': confidence,
            'confidence_reasoning': confidence_reasoning,
            'rag_used': use_rag,
            'sources_used': len(relevant_docs),
            'is_safe': is_safe
        }
        
        self.conversation_history.append(interaction)
        logger.info(f"Query processed successfully. Confidence: {confidence:.2f}")
        
        return interaction
    
    def _generate_response(self, query: str, context: str) -> str:
        """
        Generate AI response using context (simulated version)
        In production, this would call Anthropic's API
        """
        if context:
            # Context-aware response
            response = f"""Based on the study materials provided, here's what I found:

{context[:500]}...

To answer your question about "{query}":

This topic is covered in the materials above. The key concepts involve understanding the relationship between the question and the context provided. I recommend reviewing the source materials for deeper understanding.

Would you like me to explain any specific part in more detail?"""
        else:
            # Fallback response without context
            response = f"""I don't have specific study materials about "{query}" in my knowledge base yet. 

However, I can provide general guidance: This appears to be about {query.split()[0] if query.split() else 'the topic'}. 

To get better answers:
1. Add relevant study materials to the knowledge_base folder
2. Make sure your question is specific
3. Try rephrasing with key terms from your study materials

Would you like to add materials or rephrase your question?"""
        
        return response
    
    def get_conversation_history(self) -> List[Dict]:
        """Return all conversation history"""
        return self.conversation_history
    
    def save_conversation(self, filepath: str = "logs/conversation_history.json"):
        """Save conversation history to file"""
        try:
            with open(filepath, 'w') as f:
                json.dump(self.conversation_history, f, indent=2)
            logger.info(f"Conversation saved to {filepath}")
        except Exception as e:
            logger.error(f"Error saving conversation: {str(e)}")


def main():
    """Main function to run the study assistant"""
    print("=" * 60)
    print("Smart Study Assistant - RAG Enhanced AI System")
    print("=" * 60)
    print()
    
    # Initialize assistant
    try:
        assistant = StudyAssistant()
        print("✓ Study Assistant initialized successfully")
        print(f"✓ Loaded {len(assistant.retriever.documents)} documents from knowledge base")
        print()
    except Exception as e:
        print(f"✗ Error initializing assistant: {str(e)}")
        print("Please set ANTHROPIC_API_KEY environment variable")
        return
    
    # Sample queries for demonstration
    sample_queries = [
        "What is machine learning?",
        "Explain supervised learning with examples",
        "How does gradient descent work?"
    ]
    
    print("Running sample queries...\n")
    
    for i, query in enumerate(sample_queries, 1):
        print(f"\n--- Query {i} ---")
        print(f"Question: {query}")
        
        result = assistant.process_query(query)
        
        print(f"\nResponse: {result['response'][:200]}...")
        print(f"Confidence: {result['confidence']:.2f} ({result['confidence_reasoning']})")
        print(f"RAG Used: {result['rag_used']}")
        print(f"Sources: {result['sources_used']}")
        print(f"Safe: {result['is_safe']}")
    
    # Save conversation
    assistant.save_conversation()
    print("\n✓ Conversation history saved")
    print("\nDemo complete! Check logs/study_assistant.log for details")


if __name__ == "__main__":
    main()
