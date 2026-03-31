# Context File: SecuFi Emergency Fund & Life Cover Gap Analyzer

project_name: SecuFi Gap Analyzer
feature_name: Emergency Fund & Life Cover Gap Analyzer
version: 1.0
description: >
A simplified AI-driven financial protection gap analyzer for households.
It evaluates whether the household has sufficient emergency funds and
whether each earning member has adequate life insurance coverage.

actors:

- household
- household_member
- dependents

inputs:
household_members: - name: string - income: number (annual) - expenses: number (monthly or annual) - dependents: integer - existing_life_cover: number - bank_balance: number

benchmarks:
emergency*fund: 6 * total*household_expenses (monthly)
life_cover: 10 * annual_income - existing_life_cover

logic:
emergency_fund_check: - calculate total_household_expenses (monthly) - benchmark = 6 \* total_household_expenses - compare household_bank_balance vs benchmark - output adequacy status and gap amount

life_cover_check: - for each earning member:
benchmark = 10 \* annual_income
gap = benchmark - existing_life_cover
if gap > 0:
mark as underinsured
else:
mark as adequately insured

outputs:
gap_report:
emergency_fund: - status: Adequate / Inadequate - explanation: plain-language summary - gap_amount: number
life_cover: - per_member: - name: string - status: Adequate / Inadequate - explanation: plain-language summary - gap_amount: number

example_output:
emergency_fund:
status: Inadequate
explanation: "Your household has ₹3,00,000 in savings, but needs ₹4,50,000 to cover 6 months of expenses."
gap_amount: ₹1,50,000
life_cover:
members: - name: "Ravi"
status: Inadequate
explanation: "Ravi earns ₹10,00,000 annually. He needs ₹1,00,00,000 in cover but only has ₹40,00,000. Gap: ₹60,00,000."
gap_amount: ₹60,00,000 - name: "Priya"
status: Adequate
explanation: "Priya earns ₹5,00,000 annually and has ₹50,00,000 in cover, which exceeds the benchmark."
gap_amount: ₹0

usage_notes:

- This is a simplified financial model for demonstration purposes.
- Real-world implementation would require more nuanced financial planning rules.

---

Write code for above sceanrio using python.
Write tests.py file for related code.
