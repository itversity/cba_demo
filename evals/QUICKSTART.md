# RAG Evaluation Framework - Quick Start Guide

## What Was Built

A complete evaluation framework for testing RAG applications that answer questions about Toyota vehicles.

### Files Created

1. **`evals/test_cases.json`** (15 test cases)
   - Simple fact retrieval (MPG, horsepower, prices)
   - Comparison queries (best fuel economy, hybrid vs gasoline)
   - Filtering queries (AWD under $35k, which have hybrids)
   - Multi-constraint queries (7-seater SUV, electric with 200+ mile range)
   - Edge cases (features that don't exist, unspecified specs)

2. **`evals/eval_metrics.py`** (Evaluation engine)
   - `evaluate_accuracy()`: Checks if key facts are present (fuzzy matching for numbers)
   - `evaluate_citations()`: Verifies proper source attribution
   - `run_full_eval()`: Runs all tests and generates report

3. **`evals/run_eval.py`** (Test runner)
   - Loads test cases from JSON
   - Runs RAG function on each test
   - Generates detailed reports (console + JSON file)
   - Shows pass/fail with explanations

4. **`evals/README.md`** (Comprehensive documentation)
   - Setup instructions
   - Usage examples
   - Scoring criteria
   - Troubleshooting guide

5. **`evals/example_usage.py`** (Working example)
   - Shows how to integrate with your RAG function
   - Demonstrates programmatic access to results

## How to Use

### Step 1: Implement Your RAG Function

```python
def my_rag_function(query: str) -> dict:
    # Your RAG logic here
    return {
        "response": "Answer with citations [Source: document.pdf]",
        "sources": ["document.pdf"]
    }
```

### Step 2: Run Evaluation

```python
from evals.run_eval import run_evaluation

results = run_evaluation(my_rag_function)
```

### Step 3: Review Results

- Console output shows pass/fail for each test
- JSON file saved with detailed scores and explanations
- Failed tests show exactly what's missing

## Scoring System

### Accuracy (70% of score)
- ±1 MPG tolerance for fuel economy
- ±$500 tolerance for prices
- Checks for key facts and model names

### Citations (30% of score)
- Must cite source documents
- Should match expected source
- Format should be consistent

**Pass threshold:** 0.7 (70%)

## Test the Example

```bash
cd /Users/itversity/Projects/cba_demo
source venv/bin/activate
python evals/example_usage.py
```

**Note:** The example uses mock responses and will fail most tests. Replace `example_rag_function` with your actual RAG implementation.

## Key Features

✅ **15 Ground Truth Test Cases** extracted from actual Toyota PDF specifications
✅ **Fuzzy Number Matching** handles minor variations in MPG/price
✅ **Detailed Explanations** for debugging what went wrong
✅ **Citation Verification** ensures proper source attribution
✅ **Timestamped Results** automatically saved to JSON
✅ **Pass/Fail Summary** with actionable insights

## Next Steps

1. Build your RAG application
2. Replace the example function with your implementation
3. Run evaluation: `python evals/example_usage.py`
4. Review failed tests and iterate
5. Add custom test cases as needed

## Dependencies

- Python 3.10+ (using type hints)
- pypdf (installed in venv)
- Standard library only: json, re, datetime, typing

## Files Structure

```
cba_demo/
├── data/
│   └── toyota-specs/        # 8 PDF files with vehicle specs
├── evals/
│   ├── test_cases.json      # 15 ground truth test cases
│   ├── eval_metrics.py      # Evaluation functions
│   ├── run_eval.py          # Test runner
│   ├── example_usage.py     # Working example
│   ├── README.md            # Full documentation
│   └── QUICKSTART.md        # This file
└── venv/                    # Python environment with pypdf
```

## Support

- See `README.md` for comprehensive documentation
- Check example_usage.py for integration patterns
- Review eval_metrics.py for scoring logic details

