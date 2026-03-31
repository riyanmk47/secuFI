SecuFi Gap Analyzer
Overview
SecuFi Gap Analyzer is a simplified AI-driven financial protection tool that helps households understand their financial safety nets. It evaluates:

- Emergency Fund Adequacy — whether the household has enough savings to cover 6 months of expenses.
- Life Cover Adequacy — whether each earning member has sufficient life insurance (benchmark: 10× annual income minus existing cover).
  This project demonstrates how an AI agent can analyze household financial data and return structured gap reports with plain-language explanations.

Features

- Emergency Fund Check: Compares household savings against 6 months of expenses.
- Life Cover Check: Evaluates each earning member’s insurance coverage against the benchmark.
- Structured Reports: Outputs results in JSON format for system integration, with human-readable explanations.
- Pydantic Models: Ensures type safety and validation of household data.
- Test Suite: Includes pytest tests to validate calculations and model behavior.

Project Structure
.
├── analyzer.py # Core logic and Pydantic models
├── tests.py # Pytest test cases
├── README.md # Documentation

Installation
Clone the repository and install dependencies:
git clone https://github.com/your-repo/secufigap.git or extract secufigap.zip file.
cd secufigap
pip install -r requirements.txt

Dependencies:

- pydantic
- pytest

Running Tests
Run the test suite with:
pytest tests.py -v

This validates:

- Emergency fund adequacy calculation.
- Life cover gap calculation for earning members.
- Proper handling of invalid household data.

Limitations

- Simplified financial logic (real-world planning requires more nuance).
- Does not recommend specific products or providers.
- Not a substitute for professional financial advice.

License
This project is for educational and demonstration purposes. Adapt and extend as needed for production use
