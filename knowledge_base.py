# knowledge_base.py
# Contains 15 initial facts (keys) and 15 logical rules for the Loan Approval Advisor

# These are the 15 base facts the system can accept as inputs
FACTS_SCHEMA = [
    "age_over_18",                  # 1
    "has_valid_id",                 # 2
    "credit_excellent_720_plus",    # 3
    "credit_fair_600_to_719",       # 4
    "credit_poor_below_600",        # 5
    "income_over_100k",             # 6
    "income_below_50k",             # 7
    "is_employed",                  # 8
    "is_unemployed",                # 9
    "dti_below_30",                 # 10
    "dti_above_50",                 # 11
    "has_bankruptcy",               # 12
    "has_collateral",               # 13
    "has_eligible_cosigner",        # 14
    "is_existing_customer"          # 15
]

# 15 Rules allowing for multi-step reasoning to reach the 3 conclusions
RULES = [
    # STEP 1: Basic Identity & Verification
    {"name": "Rule 1", "if": ["age_over_18", "has_valid_id"], "then": "validated_identity"},
    {"name": "Rule 2", "if": ["is_existing_customer"], "then": "loyalty_status"},
    
    # STEP 2: Income & Debt Evaluation
    {"name": "Rule 3", "if": ["is_employed", "income_over_100k"], "then": "strong_income"},
    {"name": "Rule 4", "if": ["is_unemployed"], "then": "weak_income"},
    {"name": "Rule 5", "if": ["income_below_50k"], "then": "weak_income"},
    {"name": "Rule 6", "if": ["dti_below_30"], "then": "good_dti"},
    {"name": "Rule 7", "if": ["dti_above_50"], "then": "bad_dti"},
    
    # STEP 3: Risk Profiling (Multi-step reasoning)
    {"name": "Rule 8", "if": ["strong_income", "good_dti"], "then": "low_financial_risk"},
    {"name": "Rule 9", "if": ["weak_income"], "then": "high_financial_risk"},
    {"name": "Rule 10", "if": ["bad_dti"], "then": "high_financial_risk"},
    
    # STEP 4: Mitigation Factors
    {"name": "Rule 11", "if": ["has_collateral"], "then": "mitigated_risk"},
    {"name": "Rule 12", "if": ["has_eligible_cosigner"], "then": "mitigated_risk"},
    
    # STEP 5: FINAL CONCLUSIONS (The 3 required outputs)
    {"name": "Rule 13", "if": ["validated_identity", "credit_excellent_720_plus", "low_financial_risk"], "then": "CONCLUSION: Approve Loan"},
    {"name": "Rule 14", "if": ["validated_identity", "credit_poor_below_600", "mitigated_risk"], "then": "CONCLUSION: Require Co-Signer/Collateral"},
    {"name": "Rule 15", "if": ["high_financial_risk", "has_bankruptcy"], "then": "CONCLUSION: Deny Loan"}
]