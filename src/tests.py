import pytest
from analyzer import analyze_gap, HouseholdMember

def test_adequate_all():
    members = [
        HouseholdMember("Priya", 500000, 25000, 1, 6000000, 200000),
        HouseholdMember("Ravi", 1000000, 75000, 2, 12000000, 400000)
    ]
    report = analyze_gap(members)
    assert report["emergency_fund"]["status"] == "Adequate"
    assert report["emergency_fund"]["gap_amount"] == 0
    for m in report["life_cover"]["members"]:
        assert m["status"] == "Adequate"
        assert m["gap_amount"] == 0

def test_inadequate_all():
    members = [
        HouseholdMember("Priya", 500000, 25000, 1, 1000000, 50000),
        HouseholdMember("Ravi", 1000000, 75000, 2, 4000000, 100000)
    ]
    report = analyze_gap(members)
    assert report["emergency_fund"]["status"] == "Inadequate"
    assert report["emergency_fund"]["gap_amount"] > 0
    statuses = [m["status"] for m in report["life_cover"]["members"]]
    assert "Inadequate" in statuses

def test_mixed():
    members = [
        HouseholdMember("Priya", 500000, 25000, 1, 6000000, 100000),
        HouseholdMember("Ravi", 1000000, 75000, 2, 4000000, 100000)
    ]
    report = analyze_gap(members)
    assert report["emergency_fund"]["status"] == "Inadequate"
    assert report["life_cover"]["members"][0]["status"] == "Adequate"
    assert report["life_cover"]["members"][1]["status"] == "Inadequate"

if __name__ == "__main__":
    pytest.main([__file__])