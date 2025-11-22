"""
Evaluation metrics for RAG application responses.

This module provides functions to evaluate the accuracy and citation quality
of responses from a RAG (Retrieval Augmented Generation) application.
"""

import re
from typing import Dict, List, Callable, Any


def normalize_text(text: str) -> str:
    """
    Normalize text for comparison by removing extra whitespace and converting to lowercase.
    
    Args:
        text: The text to normalize
        
    Returns:
        Normalized text string
    """
    return re.sub(r'\s+', ' ', text.lower().strip())


def extract_number(text: str) -> float:
    """
    Extract the first number from a text string.
    
    Args:
        text: Text containing a number
        
    Returns:
        Extracted number as float, or 0.0 if no number found
    """
    match = re.search(r'(\d+(?:,\d+)*(?:\.\d+)?)', text)
    if match:
        return float(match.group(1).replace(',', ''))
    return 0.0


def fuzzy_match_number(response: str, expected: str, tolerance_mpg: int = 1, 
                       tolerance_price: int = 500) -> bool:
    """
    Check if numbers in response match expected values within tolerance.
    
    Args:
        response: Response text containing numbers
        expected: Expected value as string
        tolerance_mpg: Tolerance for MPG values (±1 by default)
        tolerance_price: Tolerance for price values (±$500 by default)
        
    Returns:
        True if numbers match within tolerance, False otherwise
    """
    response_num = extract_number(response)
    expected_num = extract_number(expected)
    
    if response_num == 0.0 and expected_num == 0.0:
        return False
    
    # Determine if this is a price (contains $) or MPG
    if '$' in expected:
        return abs(response_num - expected_num) <= tolerance_price
    else:
        return abs(response_num - expected_num) <= tolerance_mpg


def check_key_facts(response: str, key_facts: List[str], 
                    accept_variants: List[str] = None) -> Dict[str, Any]:
    """
    Check if all key facts are present in the response.
    
    Args:
        response: The RAG response to check
        key_facts: List of key facts that should be present
        accept_variants: Optional list of acceptable variants for key facts
        
    Returns:
        Dictionary with 'found' (list of found facts), 'missing' (list of missing facts),
        and 'partial_matches' (dict of facts with fuzzy number matches)
    """
    normalized_response = normalize_text(response)
    found = []
    missing = []
    partial_matches = {}
    
    all_variants = key_facts.copy()
    if accept_variants:
        all_variants.extend(accept_variants)
    
    for fact in key_facts:
        fact_found = False
        
        # Check for exact match (normalized)
        if normalize_text(fact) in normalized_response:
            found.append(fact)
            fact_found = True
            continue
        
        # Check variants
        if accept_variants:
            for variant in accept_variants:
                if normalize_text(variant) in normalized_response:
                    found.append(fact)
                    fact_found = True
                    break
        
        if fact_found:
            continue
            
        # Check fuzzy number matching
        if any(char.isdigit() for char in fact):
            if fuzzy_match_number(normalized_response, fact):
                partial_matches[fact] = "fuzzy_number_match"
                found.append(fact)
                fact_found = True
                continue
        
        if not fact_found:
            missing.append(fact)
    
    return {
        'found': found,
        'missing': missing,
        'partial_matches': partial_matches
    }


def evaluate_accuracy(response: str, expected: Dict[str, Any]) -> Dict[str, Any]:
    """
    Evaluate the accuracy of a RAG response against expected answer.
    
    Scoring criteria:
    - 1.0: All key facts present and correct
    - 0.5-0.9: Most facts present, some missing or fuzzy matches
    - 0.0-0.4: Many facts missing or incorrect
    
    Args:
        response: The RAG system's response text
        expected: Dictionary containing:
            - key_facts: List of facts that must be present
            - model: Expected Toyota model name
            - accept_variants: Optional list of acceptable fact variants
            
    Returns:
        Dictionary containing:
            - score: Float between 0 and 1
            - explanation: Detailed explanation of the score
            - found_facts: List of facts found in response
            - missing_facts: List of facts not found
            - partial_matches: Dict of facts with fuzzy matches
    """
    key_facts = expected.get('key_facts', [])
    expected_model = expected.get('model', '')
    accept_variants = expected.get('accept_variants', [])
    
    # Check key facts
    fact_check = check_key_facts(response, key_facts, accept_variants)
    found_facts = fact_check['found']
    missing_facts = fact_check['missing']
    partial_matches = fact_check['partial_matches']
    
    # Check model name (if not "multiple")
    model_mentioned = False
    if expected_model and expected_model != "multiple":
        normalized_response = normalize_text(response)
        if normalize_text(expected_model) in normalized_response:
            model_mentioned = True
    else:
        model_mentioned = True  # Not applicable
    
    # Calculate score
    total_facts = len(key_facts)
    if total_facts == 0:
        score = 1.0 if model_mentioned else 0.5
    else:
        fact_score = len(found_facts) / total_facts
        # Penalize slightly for partial matches
        partial_penalty = len(partial_matches) * 0.05
        fact_score = max(0, fact_score - partial_penalty)
        
        # Weight: 80% facts, 20% model mention
        if expected_model != "multiple":
            score = (fact_score * 0.8) + (0.2 if model_mentioned else 0)
        else:
            score = fact_score
    
    # Generate explanation
    explanation_parts = []
    
    if found_facts:
        explanation_parts.append(f"✓ Found {len(found_facts)}/{total_facts} key facts: {', '.join(found_facts[:3])}")
        if len(found_facts) > 3:
            explanation_parts.append(f"  ... and {len(found_facts) - 3} more")
    
    if partial_matches:
        explanation_parts.append(f"⚠ Fuzzy matches: {', '.join(partial_matches.keys())}")
    
    if missing_facts:
        explanation_parts.append(f"✗ Missing facts: {', '.join(missing_facts)}")
    
    if expected_model != "multiple":
        if model_mentioned:
            explanation_parts.append(f"✓ Correct model mentioned: {expected_model}")
        else:
            explanation_parts.append(f"✗ Model not mentioned: {expected_model}")
    
    explanation = "\n".join(explanation_parts)
    
    return {
        'score': round(score, 2),
        'explanation': explanation,
        'found_facts': found_facts,
        'missing_facts': missing_facts,
        'partial_matches': partial_matches,
        'model_mentioned': model_mentioned
    }


def extract_citations(response: str) -> List[str]:
    """
    Extract citations from response text.
    
    Looks for common citation patterns like:
    - [Source: filename]
    - (Source: filename)
    - Source: filename
    - [filename]
    
    Args:
        response: Response text potentially containing citations
        
    Returns:
        List of extracted citation strings
    """
    citations = []
    
    # Pattern 1: [Source: filename] or (Source: filename)
    pattern1 = r'[\[\(](?:Source:|source:)\s*([^\]\)]+)[\]\)]'
    citations.extend(re.findall(pattern1, response))
    
    # Pattern 2: Source: filename (not in brackets)
    pattern2 = r'(?:Source:|source:)\s*([^\n\.\,]+)'
    citations.extend(re.findall(pattern2, response))
    
    # Pattern 3: [filename] where filename looks like a document
    pattern3 = r'\[([^\]]*(?:pdf|PDF|Specifications|specifications)[^\]]*)\]'
    citations.extend(re.findall(pattern3, response))
    
    # Clean up citations
    cleaned_citations = [c.strip() for c in citations]
    
    return list(set(cleaned_citations))  # Remove duplicates


def evaluate_citations(response: str, expected_source: str = None) -> Dict[str, Any]:
    """
    Evaluate the quality of citations in a RAG response.
    
    Scoring criteria:
    - 1.0: Citations present, match expected source, consistent format
    - 0.7-0.9: Citations present but format issues or partial match
    - 0.5-0.6: Citations present but don't match expected source
    - 0.0: No citations found
    
    Args:
        response: The RAG system's response text
        expected_source: Expected source document pattern (e.g., "Toyota_Prius_Specifications")
            If None, only checks for presence of citations
            
    Returns:
        Dictionary containing:
            - score: Float between 0 and 1
            - explanation: Detailed explanation of the score
            - citations_found: List of citations extracted from response
            - matches_expected: Boolean indicating if citations match expected source
            - format_consistent: Boolean indicating if citation format is consistent
    """
    citations = extract_citations(response)
    
    # Check if citations are present
    if not citations:
        return {
            'score': 0.0,
            'explanation': "✗ No citations found in response",
            'citations_found': [],
            'matches_expected': False,
            'format_consistent': False
        }
    
    # Check if citations match expected source
    matches_expected = False
    if expected_source:
        for citation in citations:
            if expected_source.lower() in citation.lower():
                matches_expected = True
                break
    else:
        # If no expected source specified, consider it a match
        matches_expected = True
    
    # Check format consistency (all citations should follow similar pattern)
    format_consistent = True
    if len(citations) > 1:
        # Check if all citations have similar structure
        has_brackets = [('[' in c or '(' in c) for c in citations]
        has_source_prefix = [('source:' in c.lower()) for c in citations]
        
        # If mixed formats, mark as inconsistent
        if len(set(has_brackets)) > 1 or len(set(has_source_prefix)) > 1:
            format_consistent = False
    
    # Calculate score
    if matches_expected and format_consistent:
        score = 1.0
    elif matches_expected and not format_consistent:
        score = 0.85
    elif not matches_expected and format_consistent:
        score = 0.6
    else:
        score = 0.5
    
    # Generate explanation
    explanation_parts = [
        f"✓ Found {len(citations)} citation(s): {', '.join(citations[:2])}"
    ]
    
    if len(citations) > 2:
        explanation_parts.append(f"  ... and {len(citations) - 2} more")
    
    if expected_source:
        if matches_expected:
            explanation_parts.append(f"✓ Citations match expected source: {expected_source}")
        else:
            explanation_parts.append(f"✗ Citations don't match expected source: {expected_source}")
    
    if format_consistent:
        explanation_parts.append("✓ Citation format is consistent")
    else:
        explanation_parts.append("⚠ Citation format is inconsistent")
    
    explanation = "\n".join(explanation_parts)
    
    return {
        'score': round(score, 2),
        'explanation': explanation,
        'citations_found': citations,
        'matches_expected': matches_expected,
        'format_consistent': format_consistent
    }


def run_full_eval(test_cases: List[Dict[str, Any]], 
                  rag_function: Callable[[str], Dict[str, Any]]) -> Dict[str, Any]:
    """
    Run full evaluation suite on all test cases.
    
    The rag_function should accept a query string and return a dictionary with:
        - response: str (the answer text)
        - sources: list (optional list of source documents)
    
    Args:
        test_cases: List of test case dictionaries from test_cases.json
        rag_function: Callable that takes a query and returns RAG response
        
    Returns:
        Dictionary containing:
            - overall_accuracy: Average accuracy score across all tests
            - overall_citation: Average citation score across all tests
            - total_tests: Number of tests run
            - passed_tests: Number of tests with score >= 0.7
            - failed_tests: Number of tests with score < 0.7
            - results: List of detailed results for each test case
    """
    results = []
    total_accuracy = 0.0
    total_citation = 0.0
    passed_tests = 0
    failed_tests = 0
    
    for test_case in test_cases:
        test_id = test_case['id']
        query = test_case['query']
        expected_answer = test_case['expected_answer']
        must_cite = test_case.get('must_cite', True)
        expected_source = test_case.get('expected_source_pattern')
        
        try:
            # Call the RAG function
            rag_output = rag_function(query)
            response_text = rag_output.get('response', '')
            
            # Evaluate accuracy
            accuracy_eval = evaluate_accuracy(response_text, expected_answer)
            
            # Evaluate citations
            citation_eval = evaluate_citations(response_text, expected_source)
            
            # Calculate overall score for this test
            if must_cite:
                overall_score = (accuracy_eval['score'] * 0.7) + (citation_eval['score'] * 0.3)
            else:
                overall_score = accuracy_eval['score']
            
            # Track pass/fail
            if overall_score >= 0.7:
                passed_tests += 1
            else:
                failed_tests += 1
            
            total_accuracy += accuracy_eval['score']
            total_citation += citation_eval['score']
            
            # Store result
            results.append({
                'test_id': test_id,
                'query': query,
                'response': response_text[:200] + '...' if len(response_text) > 200 else response_text,
                'overall_score': round(overall_score, 2),
                'accuracy': accuracy_eval,
                'citation': citation_eval,
                'passed': overall_score >= 0.7
            })
            
        except Exception as e:
            # Handle errors gracefully
            results.append({
                'test_id': test_id,
                'query': query,
                'error': str(e),
                'overall_score': 0.0,
                'passed': False
            })
            failed_tests += 1
    
    total_tests = len(test_cases)
    
    return {
        'overall_accuracy': round(total_accuracy / total_tests, 2) if total_tests > 0 else 0.0,
        'overall_citation': round(total_citation / total_tests, 2) if total_tests > 0 else 0.0,
        'total_tests': total_tests,
        'passed_tests': passed_tests,
        'failed_tests': failed_tests,
        'pass_rate': round((passed_tests / total_tests) * 100, 1) if total_tests > 0 else 0.0,
        'results': results
    }

