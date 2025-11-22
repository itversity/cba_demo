# RAG Evaluation Framework

A comprehensive evaluation framework for testing RAG (Retrieval Augmented Generation) applications that answer questions about Toyota vehicle specifications.

## Overview

This framework provides:
- **15 ground truth test cases** covering various query types (simple facts, comparisons, filtering, multi-constraint queries, edge cases)
- **Automated accuracy evaluation** with fuzzy matching for numbers (±1 MPG, ±$500 for prices)
- **Citation quality assessment** to ensure proper source attribution
- **Detailed scoring and explanations** for debugging
- **Command-line runner** for easy integration

## Directory Structure

```
evals/
├── test_cases.json      # Ground truth test dataset (15 test cases)
├── eval_metrics.py      # Evaluation functions
├── run_eval.py          # Test runner
└── README.md            # This file
```

## Quick Start

### 1. Install Dependencies

```bash
# Already installed in your venv:
# - pypdf (for PDF parsing)
# - json, re, datetime, typing (Python standard library)
```

### 2. Create Your RAG Function

Your RAG function should accept a query string and return a dictionary with `response` and optionally `sources`:

```python
def my_rag_function(query: str) -> dict:
    """
    Your RAG implementation.
    
    Args:
        query: User's question
        
    Returns:
        dict with:
            - response: str (the answer text)
            - sources: list (optional list of source documents)
    """
    # Your RAG logic here
    # ...
    
    return {
        "response": "The Prius has 58 MPG city and 53 MPG highway. [Source: Toyota_Prius_Specifications.pdf]",
        "sources": ["Toyota_Prius_Specifications.pdf"]
    }
```

### 3. Run Evaluation

```python
from evals.run_eval import run_evaluation

# Run evaluation on your RAG function
results = run_evaluation(my_rag_function)

# Results saved to: evals/results_YYYYMMDD_HHMMSS.json
```

## Test Cases Overview

The framework includes 15 test cases covering:

### Simple Fact Retrieval (3 cases)
- "What's the MPG of the Prius?"
- "How much horsepower does the Camry V6 have?"
- "What is the starting price of the RAV4?"

### Comparison Queries (2 cases)
- "Which Toyota has the best fuel economy?"
- "Compare the horsepower of the Highlander hybrid vs the gasoline version"

### Filtering Queries (2 cases)
- "Show me AWD models under $35k"
- "Which Toyota vehicles have hybrid options?"

### Multi-Constraint Queries (2 cases)
- "7-seater SUV with good towing capacity"
- "Electric vehicle with at least 200 miles of range"

### Edge Cases (2 cases)
- "Does Corolla have a plug-in hybrid?" (Answer: No)
- "What is the towing capacity of the Camry?" (Answer: Not specified)

### Specific Queries (4 cases)
- Price comparisons between trims
- Electric range questions
- Technology feature availability
- Price range filtering

## Scoring Criteria

### Accuracy Score (0.0 - 1.0)

- **1.0**: All key facts present and correct
- **0.7-0.9**: Most facts present, some fuzzy matches
- **0.5-0.6**: Some facts present, many missing
- **0.0-0.4**: Many facts missing or incorrect

**Fuzzy Matching:**
- MPG values: ±1 MPG tolerance (e.g., 58 MPG accepts 57-59)
- Prices: ±$500 tolerance (e.g., $28,000 accepts $27,500-$28,500)

### Citation Score (0.0 - 1.0)

- **1.0**: Citations present, match expected source, consistent format
- **0.7-0.9**: Citations present with format issues or partial match
- **0.5-0.6**: Citations present but don't match expected source
- **0.0**: No citations found

### Overall Score

For tests requiring citations (most tests):
```
Overall Score = (Accuracy × 0.7) + (Citations × 0.3)
```

**Pass Threshold:** 0.7 or higher

## Using the Evaluation Framework

### Basic Usage

```python
from evals.run_eval import run_evaluation

def my_rag_function(query: str) -> dict:
    # Your implementation
    return {"response": "answer with citations"}

# Run evaluation
results = run_evaluation(
    rag_function=my_rag_function,
    test_cases_path="test_cases.json",  # Optional, default shown
    output_path=None,  # Optional, auto-generates timestamped file
    verbose=True  # Optional, prints detailed output
)

# Access results
print(f"Pass rate: {results['pass_rate']}%")
print(f"Accuracy: {results['overall_accuracy']}")
print(f"Citations: {results['overall_citation']}")
```

### Advanced Usage: Custom Test Cases

You can create additional test cases by following the JSON structure:

```json
{
  "id": "unique_test_id",
  "query": "Your question here",
  "expected_answer": {
    "key_facts": ["Fact 1", "Fact 2", "Fact 3"],
    "model": "Model Name",
    "accept_variants": ["Alternative phrasing", "Another variant"]
  },
  "must_cite": true,
  "expected_source_pattern": "Expected_Source_Document_Name"
}
```

### Using Individual Evaluation Functions

You can also use the evaluation functions directly:

```python
from evals.eval_metrics import evaluate_accuracy, evaluate_citations

# Evaluate accuracy only
response = "The Prius gets 58 MPG in the city."
expected = {
    "key_facts": ["58 MPG city"],
    "model": "Prius"
}
accuracy_result = evaluate_accuracy(response, expected)
print(accuracy_result['score'])  # 0.0 - 1.0
print(accuracy_result['explanation'])  # Detailed explanation

# Evaluate citations only
citation_result = evaluate_citations(
    response="... [Source: Toyota_Prius_Specifications.pdf]",
    expected_source="Toyota_Prius_Specifications"
)
print(citation_result['score'])  # 0.0 - 1.0
print(citation_result['explanation'])  # Detailed explanation
```

## Understanding Results

### Console Output

The evaluation prints:
1. **Summary Report**: Overall scores, pass rate, test counts
2. **Individual Results**: Each test with pass/fail status and scores
3. **Failed Tests Details**: Detailed debugging info for failures

Example output:
```
================================================================================
EVALUATION SUMMARY
================================================================================

Overall Scores:
  Accuracy:  0.85 / 1.00
  Citations: 0.92 / 1.00

Test Results:
  Total Tests: 15
  Passed:      13 (86.7%)
  Failed:      2

================================================================================
INDIVIDUAL TEST RESULTS
================================================================================

1. [✓ PASS] simple_fact_1 (Score: 0.95)
   Query: What's the MPG of the Prius?
   Accuracy: 0.95
   ✓ Found 2/2 key facts: 58 MPG city, 53 MPG highway
   ✓ Correct model mentioned: Prius
   Citations: 1.00
   ✓ Found 1 citation(s): Toyota_Prius_Specifications.pdf
   ✓ Citations match expected source: Toyota_Prius_Specifications
   ✓ Citation format is consistent
```

### Results JSON File

Results are saved to `results_YYYYMMDD_HHMMSS.json` with detailed information:

```json
{
  "overall_accuracy": 0.85,
  "overall_citation": 0.92,
  "total_tests": 15,
  "passed_tests": 13,
  "failed_tests": 2,
  "pass_rate": 86.7,
  "results": [
    {
      "test_id": "simple_fact_1",
      "query": "What's the MPG of the Prius?",
      "response": "The Prius gets 58 MPG city...",
      "overall_score": 0.95,
      "accuracy": {
        "score": 0.95,
        "explanation": "✓ Found 2/2 key facts...",
        "found_facts": ["58 MPG city", "53 MPG highway"],
        "missing_facts": [],
        "partial_matches": {}
      },
      "citation": {
        "score": 1.0,
        "explanation": "✓ Found 1 citation(s)...",
        "citations_found": ["Toyota_Prius_Specifications.pdf"],
        "matches_expected": true
      },
      "passed": true
    }
  ]
}
```

## Adding New Test Cases

To add new test cases to `test_cases.json`:

1. **Choose a unique ID**: Use descriptive prefixes like `simple_fact_`, `comparison_`, etc.
2. **Write the query**: Phrase as a natural user question
3. **Define key facts**: List 1-5 critical facts that must appear in the response
4. **Specify the model**: Toyota model name or "multiple" for multi-model queries
5. **Add variants** (optional): Alternative phrasings that should be accepted
6. **Set citation requirements**: Usually `true`, set to `false` for general queries
7. **Specify expected source** (optional): Document that should be cited

Example:
```json
{
  "id": "new_test_1",
  "query": "What's the towing capacity of the Tacoma?",
  "expected_answer": {
    "key_facts": ["towing capacity", "Tacoma"],
    "model": "Tacoma",
    "accept_variants": ["tow capacity", "can tow"]
  },
  "must_cite": true,
  "expected_source_pattern": "Toyota_Tacoma_Specifications"
}
```

## Troubleshooting

### Low Accuracy Scores

**Problem**: Many facts marked as missing

**Solutions**:
- Check if your RAG is retrieving relevant documents
- Verify response includes specific numbers and model names
- Review `missing_facts` in detailed results
- Add accept_variants for alternative phrasings

### Low Citation Scores

**Problem**: Citations not detected or don't match

**Solutions**:
- Ensure citations follow a standard format: `[Source: filename]` or `(Source: filename)`
- Include source document names in citations
- Make sure citations are consistently formatted across responses

### Common Citation Patterns Detected

The framework recognizes these citation patterns:
- `[Source: Toyota_Prius_Specifications.pdf]`
- `(Source: Toyota_Prius_Specifications)`
- `Source: Toyota_Prius_Specifications.pdf`
- `[Toyota_Prius_Specifications.pdf]`

## Best Practices

1. **Test Incrementally**: Run on a few test cases first to debug issues
2. **Review Failed Tests**: Use the detailed failure output to improve your RAG
3. **Monitor Trends**: Track scores over time as you improve your system
4. **Customize Test Cases**: Add domain-specific cases relevant to your use case
5. **Iterate on Prompts**: Use evaluation results to refine your RAG prompts
6. **Validate Sources**: Ensure your RAG cites the correct source documents

## Technical Details

### Fuzzy Matching Algorithm

Numbers are extracted and compared with tolerance:
- Extract first number from text using regex
- Compare with ±1 for MPG values
- Compare with ±$500 for price values

### Citation Extraction

Multiple patterns recognized:
- Bracketed sources: `[Source: ...]`, `[filename]`
- Parenthetical sources: `(Source: ...)`
- Plain sources: `Source: ...`

### Score Calculation

**Accuracy**: 
- 80% weight on key facts present
- 20% weight on model name mentioned
- Small penalty (5% per fact) for fuzzy matches

**Citations**:
- Full credit for matching expected source with consistent format
- Partial credit for presence without expected match
- Zero credit if no citations found

## Example Integration

Here's a complete example integrating with a hypothetical RAG system:

```python
# my_rag_app.py
from evals.run_eval import run_evaluation
import my_vector_db
import my_llm_client

def my_rag_function(query: str) -> dict:
    # 1. Retrieve relevant documents
    docs = my_vector_db.search(query, top_k=3)
    
    # 2. Format prompt with retrieved docs
    context = "\n\n".join([doc.content for doc in docs])
    prompt = f"Context:\n{context}\n\nQuestion: {query}\n\nAnswer with citations:"
    
    # 3. Generate response
    response = my_llm_client.complete(prompt)
    
    # 4. Return formatted result
    return {
        "response": response,
        "sources": [doc.source for doc in docs]
    }

if __name__ == "__main__":
    # Run evaluation
    results = run_evaluation(my_rag_function)
    
    # Check if passed
    if results['pass_rate'] >= 80:
        print("✓ RAG system passed evaluation!")
    else:
        print("✗ RAG system needs improvement")
        print(f"Pass rate: {results['pass_rate']}%")
```

## License

This evaluation framework is provided as-is for testing RAG applications.

## Support

For issues or questions:
1. Check the "Troubleshooting" section above
2. Review the detailed explanations in evaluation results
3. Examine the source code in `eval_metrics.py` for scoring logic

