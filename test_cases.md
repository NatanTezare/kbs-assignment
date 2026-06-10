LOAN ADVISOR SYSTEM TESTING AND EVALUATION

This document outlines the five distinct evaluation profiles used to validate the inference engine.

TEST CASE 1: EXCELLENT CREDIT APPROVAL PROFILE

Input Configuration:
Is it true that: Age Over 18? y
Is it true that: Has Valid Id? y
Is it true that: Credit Excellent 720 Plus? y
Is it true that: Income Over 100k? y
Is it true that: Is Employed? y
Is it true that: Dti Below 30? y
All other inputs: n

Expected System Output:
Triggered Rule 1: Because [age_over_18, has_valid_id], inferred -> validated_identity
Triggered Rule 3: Because [is_employed, income_over_100k], inferred -> strong_income
Triggered Rule 6: Because [dti_below_30], inferred -> good_dti
Triggered Rule 8: Because [strong_income, good_dti], inferred -> low_financial_risk
Triggered Rule 13: Because [validated_identity, credit_excellent_720_plus, low_financial_risk], inferred -> CONCLUSION: Approve Loan

TEST CASE 2: POOR CREDIT WITH MITIGATION PROFILE

Input Configuration:
Is it true that: Age Over 18? y
Is it true that: Has Valid Id? y
Is it true that: Credit Poor Below 600? y
Is it true that: Has Collateral? y
All other inputs: n

Expected System Output:
Triggered Rule 1: Because [age_over_18, has_valid_id], inferred -> validated_identity
Triggered Rule 11: Because [has_collateral], inferred -> mitigated_risk
Triggered Rule 14: Because [validated_identity, credit_poor_below_600, mitigated_risk], inferred -> CONCLUSION: Require Co-Signer/Collateral

TEST CASE 3: HIGH RISK DEBT REJECTION PROFILE

Input Configuration:
Is it true that: Dti Above 50? y
Is it true that: Has Bankruptcy? y
All other inputs: n

Expected System Output:
Triggered Rule 7: Because [dti_above_50], inferred -> bad_dti
Triggered Rule 10: Because [bad_dti], inferred -> high_financial_risk
Triggered Rule 15: Because [high_financial_risk, has_bankruptcy], inferred -> CONCLUSION: Deny Loan

TEST CASE 4: UNEMPLOYED HIGH RISK REJECTION PROFILE

Input Configuration:
Is it true that: Is Unemployed? y
Is it true that: Has Bankruptcy? y
All other inputs: n

Expected System Output:
Triggered Rule 4: Because [is_unemployed], inferred -> weak_income
Triggered Rule 9: Because [weak_income], inferred -> high_financial_risk
Triggered Rule 15: Because [high_financial_risk, has_bankruptcy], inferred -> CONCLUSION: Deny Loan

TEST CASE 5: INCOMPLETE DATA MANUAL REVIEW PROFILE

Input Configuration:
Is it true that: Age Over 18? y
Is it true that: Has Valid Id? y
All other inputs: n

Expected System Output:
Triggered Rule 1: Because [age_over_18, has_valid_id], inferred -> validated_identity
Final Recommendation: CONCLUSION: Manual Review Required (Data does not strictly match Approve/Deny/Co-Sign thresholds)