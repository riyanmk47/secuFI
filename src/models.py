from typing import List, Dict
from pydantic import BaseModel


# -----------------------------
# Input Models
# -----------------------------

class HouseholdMember(BaseModel):
    name: str
    income: int  # annual
    expenses: int  # monthly
    dependents: int
    existing_life_cover: int
    bank_balance: int


class Household(BaseModel):
    id: str
    name: str
    members: List[HouseholdMember]


# -----------------------------
# Output Models
# -----------------------------

class EmergencyFundReport(BaseModel):
    status: str
    explanation: str
    gap_amount: int


class LifeCoverReport(BaseModel):
    name: str
    status: str
    explanation: str
    gap_amount: int


class GapReport(BaseModel):
    household: str
    emergency_fund: EmergencyFundReport
    life_cover: List[LifeCoverReport]

