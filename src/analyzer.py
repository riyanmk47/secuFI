class HouseholdMember:
    def __init__(self, name, income, expenses, dependents, existing_life_cover, bank_balance):
        self.name = name
        self.income = income  # annual
        self.expenses = expenses  # monthly
        self.dependents = dependents
        self.existing_life_cover = existing_life_cover
        self.bank_balance = bank_balance

def analyze_gap(household_members):
    # 1. Calculate total monthly expenses
    total_monthly_expenses = sum(m.expenses for m in household_members)
    # 2. Emergency fund benchmark
    emergency_benchmark = 6 * total_monthly_expenses
    # 3. Total household bank balance
    total_bank_balance = sum(m.bank_balance for m in household_members)
    # 4. Emergency fund adequacy
    emergency_gap = emergency_benchmark - total_bank_balance
    if emergency_gap > 0:
        emergency_status = "Inadequate"
        emergency_explanation = (
            f"Your household has ₹{total_bank_balance:,} in savings, but needs ₹{emergency_benchmark:,} "
            f"to cover 6 months of expenses."
        )
    else:
        emergency_status = "Adequate"
        emergency_explanation = (
            f"Your household has ₹{total_bank_balance:,} in savings, which is sufficient to cover 6 months of expenses."
        )
        emergency_gap = 0

    # 5. Life cover check per member
    life_cover_members = []
    for m in household_members:
        benchmark = 10 * m.income
        gap = benchmark - m.existing_life_cover
        if gap > 0:
            status = "Inadequate"
            explanation = (
                f"{m.name} earns ₹{m.income:,} annually. He/She needs ₹{benchmark:,} in cover but only has "
                f"₹{m.existing_life_cover:,}. Gap: ₹{gap:,}."
            )
        else:
            status = "Adequate"
            explanation = (
                f"{m.name} earns ₹{m.income:,} annually and has ₹{m.existing_life_cover:,} in cover, "
                "which exceeds the benchmark."
            )
            gap = 0
        life_cover_members.append({
            "name": m.name,
            "status": status,
            "explanation": explanation,
            "gap_amount": gap
        })

    # 6. Output report
    return {
        "emergency_fund": {
            "status": emergency_status,
            "explanation": emergency_explanation,
            "gap_amount": emergency_gap
        },
        "life_cover": {
            "members": life_cover_members
        }
    }

# Example usage:
members = [
    HouseholdMember("Ravi", 1000000, 75000, 2, 4000000, 200000),
    HouseholdMember("Priya", 500000, 25000, 1, 5000000, 100000)
]
report = analyze_gap(members)
print(report)