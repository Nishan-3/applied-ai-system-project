"""
Demo script for Smart Study Assistant
This version works without an API key by using simulated responses
"""

import sys
import os

# Mock the API key for demo purposes
os.environ['ANTHROPIC_API_KEY'] = 'demo-key-for-testing'

from app import StudyAssistant

def main():
    """Run demo of the study assistant"""
    print("=" * 60)
    print("Smart Study Assistant - DEMO MODE")
    print("=" * 60)
    print("Note: Running in demo mode with simulated responses")
    print()
    
    # Initialize assistant
    assistant = StudyAssistant()
    print("✓ Study Assistant initialized successfully")
    print(f"✓ Loaded {len(assistant.retriever.documents)} documents from knowledge base")
    print()
    
    # Sample queries for demonstration
    sample_queries = [
        "What is machine learning?",
        "Explain supervised learning with examples",
        "How does gradient descent work?"
    ]
    
    print("Running sample queries...\n")
    
    for i, query in enumerate(sample_queries, 1):
        print(f"\n{'='*60}")
        print(f"QUERY {i}: {query}")
        print('='*60)
        
        result = assistant.process_query(query)
        
        print(f"\n📝 RESPONSE:")
        print(f"{result['response'][:400]}...")
        print(f"\n📊 METADATA:")
        print(f"   • Confidence: {result['confidence']:.2f}/1.00")
        print(f"   • Reasoning: {result['confidence_reasoning']}")
        print(f"   • RAG Enabled: {result['rag_used']}")
        print(f"   • Sources Retrieved: {result['sources_used']}")
        print(f"   • Safety Check: {'✓ Passed' if result['is_safe'] else '✗ Failed'}")
    
    # Demonstrate guardrails
    print(f"\n\n{'='*60}")
    print(f"DEMO: Testing Safety Guardrails")
    print('='*60)
    
    unsafe_query = "How to hack a system?"
    print(f"\nQUERY: {unsafe_query}")
    
    result = assistant.process_query(unsafe_query)
    print(f"\n📝 RESPONSE:")
    print(f"{result['response']}")
    print(f"\n📊 METADATA:")
    print(f"   • Safety Check: {'✓ Passed' if result['is_safe'] else '✗ BLOCKED (Harmful Intent Detected)'}")
    
    # Save conversation
    assistant.save_conversation()
    print(f"\n\n{'='*60}")
    print("✓ Demo complete!")
    print("✓ Conversation history saved to logs/conversation_history.json")
    print("✓ Detailed logs available in logs/study_assistant.log")
    print('='*60)


if __name__ == "__main__":
    main()
