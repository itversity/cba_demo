"""
Example usage of the RAG evaluation framework.

This demonstrates how to integrate your RAG function with the evaluation system.
"""

from evals.run_eval import run_evaluation


def example_rag_function(query: str) -> dict:
    """
    Example RAG function - replace this with your actual implementation.
    
    Your RAG function should:
    1. Take a query string as input
    2. Retrieve relevant documents from your vector database
    3. Generate a response using your LLM
    4. Return a dict with 'response' (required) and optionally 'sources'
    
    Args:
        query: User's question about Toyota vehicles
        
    Returns:
        dict with:
            - response: str (the answer text with citations)
            - sources: list (optional, list of source document names)
    """
    # This is a mock implementation - replace with your actual RAG logic
    
    # Example responses for demonstration
    responses = {
        "prius mpg": {
            "response": "The Toyota Prius achieves 58 MPG in the city and 53 MPG on the highway. [Source: Toyota_Prius_Specifications.pdf]",
            "sources": ["Toyota_Prius_Specifications.pdf"]
        },
        "camry v6 horsepower": {
            "response": "The Camry V6 engine produces 301 HP. [Source: Toyota_Camry_Specifications.pdf]",
            "sources": ["Toyota_Camry_Specifications.pdf"]
        }
    }
    
    # Simple keyword matching for demo (replace with your actual retrieval logic)
    query_lower = query.lower()
    for keywords, response_data in responses.items():
        if all(word in query_lower for word in keywords.split()):
            return response_data
    
    # Default response
    return {
        "response": "I don't have information about that. Please check the Toyota specifications.",
        "sources": []
    }


def main():
    """
    Main function demonstrating evaluation usage.
    """
    print("RAG Evaluation Framework - Example Usage")
    print("=" * 80)
    print("\nThis example shows how to evaluate your RAG function.")
    print("Replace 'example_rag_function' with your actual implementation.\n")
    
    # Run the evaluation
    results = run_evaluation(
        rag_function=example_rag_function,
        test_cases_path="test_cases.json",
        verbose=True
    )
    
    # You can also access specific results programmatically
    print("\n" + "=" * 80)
    print("PROGRAMMATIC ACCESS TO RESULTS")
    print("=" * 80)
    
    print(f"\nOverall Performance:")
    print(f"  - Accuracy Score: {results['overall_accuracy']}")
    print(f"  - Citation Score: {results['overall_citation']}")
    print(f"  - Pass Rate: {results['pass_rate']}%")
    print(f"  - Tests Passed: {results['passed_tests']}/{results['total_tests']}")
    
    # Example: Get all failed test IDs
    failed_tests = [r['test_id'] for r in results['results'] if not r.get('passed', False)]
    if failed_tests:
        print(f"\nFailed Tests: {', '.join(failed_tests)}")
    else:
        print("\nAll tests passed! 🎉")


if __name__ == "__main__":
    main()

