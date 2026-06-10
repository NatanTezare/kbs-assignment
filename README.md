LOAN APPROVAL ADVISOR KNOWLEDGE BASED SYSTEM

PROBLEM BEING SOLVED
The manual evaluation of loan applications is time consuming and prone to human error or inconsistent policy enforcement. This system automates the preliminary screening of applicants by encoding institutional lending guidelines into a structured rule based expert system. It evaluates identity validity, credit history tiering, income stability, debt structures, and risk mitigation elements to output an immediate automated lending recommendation.

FACTS USED BY THE SYSTEM
The knowledge base utilizes 15 distinct structural facts:

age_over_18: Applicant is an adult

has_valid_id: Government issued identification present

credit_excellent_720_plus: Premium credit score tier

credit_fair_600_to_719: Standard credit score tier

credit_poor_below_600: Subprime credit score tier

income_over_100k: High earning capacity

income_below_50k: Restricted earning capacity

is_employed: Active employment verification

is_unemployed: No active primary employment

dti_below_30: Favorable debt to income ratio

dti_above_50: Hazardous debt to income ratio

has_bankruptcy: Record of financial insolvency

has_collateral: Verifiable assets offered as security

has_eligible_cosigner: Guarantor present

is_existing_customer: Active internal banking history

RULES ENCODED IN THE SYSTEM
The system contains 15 explicit rules split into logical tiers:
Rule 1: Identity verification check
Rule 2: Existing customer loyalty tracking
Rule 3: High income tier classification
Rule 4: Unemployment financial constraint logging
Rule 5: Low income tier classification
Rule 6: Low debt overhead evaluation
Rule 7: High debt overhead evaluation
Rule 8: Low financial risk state induction
Rule 9: Income based high financial risk induction
Rule 10: Debt based high financial risk induction
Rule 11: Asset based risk mitigation tracking
Rule 12: Guarantor based risk mitigation tracking
Rule 13: Standard approval criteria evaluation
Rule 14: Co-signer requirement criteria evaluation
Rule 15: Outright rejection criteria evaluation

HOW INFERENCE WORKS
The system uses a Forward Chaining inference methodology to implement data driven reasoning. The execution engine works in multiple cycles:
First, it ingests raw boolean states from the user interface and adds them to a known facts database.
Second, it enters a continuous evaluation loop. It scans the knowledge base for rules whose conditions are entirely satisfied by the current facts database.
Third, when a rule fires, its conclusion is injected back into the facts database as a new fact. This allows for multi-step reasoning, where intermediate statuses like low financial risk or high financial risk are established before triggering the final loan conclusions.
The process halts automatically when an iteration completes without discovering any new information.

HOW TO RUN THE SYSTEM
To execute the interactive loan expert advisor system, verify you are inside the project root folder and execute the script using your python interpreter via the terminal:

python main.py