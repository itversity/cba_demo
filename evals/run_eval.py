"""
Command-line runner for RAG evaluation framework.

This script loads test cases and runs them through your RAG application,
generating a detailed evaluation report.
"""

import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Callable
from eval_metrics import run_full_eval


def load_test_cases(test_cases_path: str = "test_cases.json") -> list:
    """
    Load test cases from JSON file.
    
    Args:
        test_cases_path: Path to test cases JSON file
        
    Returns:
        List of test case dictionaries
        
    Raises:
        FileNotFoundError: If test cases file doesn't exist
        json.JSONDecodeError: If test cases file is invalid JSON
    """
    path = Path(__file__).parent / test_cases_path
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            test_cases = json.load(f)
        print(f"✓ Loaded {len(test_cases)} test cases from {path}")
        return test_cases
    except FileNotFoundError:
        print(f"✗ Error: Test cases file not found at {path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"✗ Error: Invalid JSON in test cases file: {e}")
        sys.exit(1)


def save_results(results: Dict[str, Any], output_path: str = None) -> str:
    """
    Save evaluation results to JSON file.
    
    Args:
        results: Results dictionary from run_full_eval
        output_path: Optional custom output path
        
    Returns:
        Path where results were saved
    """
    if output_path is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = Path(__file__).parent / f"results_{timestamp}.json"
    else:
        output_path = Path(output_path)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    return str(output_path)


def print_summary(results: Dict[str, Any]) -> None:
    """
    Print a formatted summary of evaluation results.
    
    Args:
        results: Results dictionary from run_full_eval
    """
    print("\n" + "="*80)
    print("EVALUATION SUMMARY")
    print("="*80)
    
    print(f"\nOverall Scores:")
    print(f"  Accuracy:  {results['overall_accuracy']:.2f} / 1.00")
    print(f"  Citations: {results['overall_citation']:.2f} / 1.00")
    
    print(f"\nTest Results:")
    print(f"  Total Tests: {results['total_tests']}")
    print(f"  Passed:      {results['passed_tests']} ({results['pass_rate']:.1f}%)")
    print(f"  Failed:      {results['failed_tests']}")
    
    # Print individual test results
    print(f"\n{'='*80}")
    print("INDIVIDUAL TEST RESULTS")
    print("="*80)
    
    for i, result in enumerate(results['results'], 1):
        status = "✓ PASS" if result.get('passed', False) else "✗ FAIL"
        score = result.get('overall_score', 0.0)
        test_id = result['test_id']
        query = result['query']
        
        print(f"\n{i}. [{status}] {test_id} (Score: {score:.2f})")
        print(f"   Query: {query}")
        
        if 'error' in result:
            print(f"   Error: {result['error']}")
        else:
            # Print accuracy details
            if 'accuracy' in result:
                acc = result['accuracy']
                print(f"   Accuracy: {acc['score']:.2f}")
                print(f"   {acc['explanation']}")
            
            # Print citation details
            if 'citation' in result:
                cit = result['citation']
                print(f"   Citations: {cit['score']:.2f}")
                print(f"   {cit['explanation']}")
    
    print("\n" + "="*80)


def print_failed_tests(results: Dict[str, Any]) -> None:
    """
    Print detailed information about failed tests for debugging.
    
    Args:
        results: Results dictionary from run_full_eval
    """
    failed = [r for r in results['results'] if not r.get('passed', False)]
    
    if not failed:
        print("\n✓ All tests passed!")
        return
    
    print("\n" + "="*80)
    print(f"FAILED TESTS DETAILS ({len(failed)} tests)")
    print("="*80)
    
    for i, result in enumerate(failed, 1):
        print(f"\n{i}. Test ID: {result['test_id']}")
        print(f"   Query: {result['query']}")
        print(f"   Overall Score: {result.get('overall_score', 0.0):.2f}")
        
        if 'error' in result:
            print(f"   Error: {result['error']}")
            continue
        
        print(f"\n   Response Preview:")
        print(f"   {result.get('response', 'N/A')}")
        
        if 'accuracy' in result:
            acc = result['accuracy']
            print(f"\n   Accuracy Issues:")
            if acc.get('missing_facts'):
                print(f"   - Missing: {', '.join(acc['missing_facts'])}")
            if not acc.get('model_mentioned'):
                print(f"   - Model not mentioned")
        
        if 'citation' in result:
            cit = result['citation']
            if not cit.get('citations_found'):
                print(f"\n   Citation Issues:")
                print(f"   - No citations found")
            elif not cit.get('matches_expected'):
                print(f"\n   Citation Issues:")
                print(f"   - Citations don't match expected source")
        
        print("\n   " + "-"*76)


def run_evaluation(rag_function: Callable[[str], Dict[str, Any]], 
                   test_cases_path: str = "test_cases.json",
                   output_path: str = None,
                   verbose: bool = True) -> Dict[str, Any]:
    """
    Run the complete evaluation suite.
    
    Args:
        rag_function: Your RAG function that takes a query string and returns
                     a dict with 'response' and optionally 'sources'
        test_cases_path: Path to test cases JSON file (default: "test_cases.json")
        output_path: Optional path to save results JSON
        verbose: Whether to print detailed output (default: True)
        
    Returns:
        Dictionary with evaluation results
        
    Example:
        >>> def my_rag_function(query: str) -> dict:
        ...     # Your RAG implementation
        ...     return {"response": "...", "sources": ["..."]}
        >>> 
        >>> results = run_evaluation(my_rag_function)
    """
    # Load test cases
    test_cases = load_test_cases(test_cases_path)
    
    # Run evaluation
    if verbose:
        print(f"\nRunning evaluation on {len(test_cases)} test cases...")
        print("This may take a moment...\n")
    
    results = run_full_eval(test_cases, rag_function)
    
    # Save results
    results_path = save_results(results, output_path)
    
    if verbose:
        print(f"\n✓ Results saved to: {results_path}")
        
        # Print summary
        print_summary(results)
        
        # Print failed tests details
        print_failed_tests(results)
    
    return results


def main():
    """
    Main entry point for command-line usage.
    
    This is a template - you need to import and provide your own RAG function.
    """
    print("="*80)
    print("RAG EVALUATION FRAMEWORK")
    print("="*80)
    
    print("\nTo use this evaluation framework:")
    print("1. Import this module in your code")
    print("2. Pass your RAG function to run_evaluation()")
    print("\nExample:")
    print("  from evals.run_eval import run_evaluation")
    print("  results = run_evaluation(my_rag_function)")
    print("\nFor a working example, see the README.md file.")
    print("="*80)


if __name__ == "__main__":
    main()

