# 💰 Loan Approval Advisor — Knowledge-Based Expert System

🚀 **APT 3020: Reasoning and Inferencing — Quiz 1** United States International University-Africa  

---

## 🎯 Problem Statement
The manual evaluation of traditional credit and loan applications is inherently time-consuming, bottlenecked by operational constraints, and highly susceptible to human error or inconsistent policy enforcement. 

This project implements an automated, deterministic **Knowledge-Based System (KBS)** designed to streamline financial screening. By encoding formal institutional underwriting rules into a programmatic expert system, this application ingests applicant profile metrics (identity validity, credit tiers, income indicators, debt-to-income overhead, and risk mitigators), executes multi-step forward-chaining inference, logs full logical justifications via an explanation facility, and delivers an immediate lending recommendation.

---

## 🗺️ Knowledge Representation: Semantic Network
The structural relationships, multi-step logical transitions, and paths from base user inputs to final decision spaces are fully mapped in the system diagram below:

📌 **System Architecture Map:** ![Semantic Network](diagrams/semantic_network.png)

---

## 📋 Facts Inventory
The system maintains a repository of **15 discrete base facts** split across demographic identifiers, credit history metrics, income tiers, and leverage ratios:

| Fact Identifier | Description |
| :--- | :--- |
| `age_over_18` | Applicant is an adult of legal age |
| `has_valid_id` | Government-issued national identification is verified |
| `credit_excellent_720_plus` | Applicant sits in the premium prime credit score tier |
| `credit_fair_600_to_719` | Applicant sits in the standard near-prime credit tier |
| `credit_poor_below_600` | Applicant sits in the high-risk subprime credit tier |
| `income_over_100k` | Applicant possesses a premium tier earning capacity |
| `income_below_50k` | Applicant possesses a highly restricted earning capacity |
| `is_employed` | Active primary employment verification confirmed |
| `is_unemployed` | No verifiable primary active employment source |
| `dti_below_30` | Favorable debt-to-income margin (low debt overhead) |
| `dti_above_50` | Critical debt-to-income margin (hazardous leverage) |
| `has_bankruptcy` | Historical record of legal financial insolvency within 5 years |
| `has_collateral` | High-value physical asset pledged as credit security |
| `has_eligible_cosigner` | Legally binding third-party financial guarantor present |
| `is_existing_customer` | Established internal banking history in positive standing |

---

## ⚙️ Rules Engine Configuration
The knowledge base links primitive inputs to production classifications using **15 explicit conditional rules** to support complex risk induction:

* **Identity & Onboarding:**
    * **Rule 1:** `IF` `age_over_18` AND `has_valid_id` `THEN` `validated_identity`
    * **Rule 2:** `IF` `is_existing_customer` `THEN` `loyalty_status`
* **Income & Debt Profiling:**
    * **Rule 3:** `IF` `is_employed` AND `income_over_100k` `THEN` `strong_income`
    * **Rule 4:** `IF` `is_unemployed` `THEN` `weak_income`
    * **Rule 5:** `IF` `income_below_50k` `THEN` `weak_income`
    * **Rule 6:** `IF` `dti_below_30` `THEN` `good_dti`
    * **Rule 7:** `IF` `dti_above_50` `THEN` `bad_dti`
* **Intermediate Structural Inferences:**
    * **Rule 8:** `IF` `strong_income` AND `good_dti` `THEN` `low_financial_risk`
    * **Rule 9:** `IF` `weak_income` `THEN` `high_financial_risk`
    * **Rule 10:** `IF` `bad_dti` `THEN` `high_financial_risk`
* **Risk Mitigation Fallbacks:**
    * **Rule 11:** `IF` `has_collateral` `THEN` `mitigated_risk`
    * **Rule 12:** `IF` `has_eligible_cosigner` `THEN` `mitigated_risk`
* **Lending Conclusions:**
    * **Rule 13:** `IF` `validated_identity` AND `credit_excellent_720_plus` AND `low_financial_risk` `THEN` `CONCLUSION: Approve Loan`
    * **Rule 14:** `IF` `validated_identity` AND `credit_poor_below_600` AND `mitigated_risk` `THEN` `CONCLUSION: Require Co-Signer/Collateral`
    * **Rule 15:** `IF` `high_financial_risk` AND `has_bankruptcy` `THEN` `CONCLUSION: Deny Loan`

---

## 🧠 Inference Engine Mechanics
The execution engine employs a data-driven **Forward Chaining** approach to deduce decisions dynamically:
1.  **State Ingestion:** The console prompts the client to assert state values, populating a `known_facts` cache.
2.  **Iterative Cycle Resolution:** The engine performs continuous validation sweeps across the rules catalog. If all conditions in a rule's `IF` clause match the cache, the rule fires.
3.  **Fact Injection:** Newly inferred states (like `low_financial_risk`) are added back to the active cache, enabling **multi-step reasoning** paths to satisfy downstream dependencies.
4.  **Termination & Trace:** The engine halts processing safely when a cycle finishes with zero new facts discovered, outputting the complete chronological evaluation execution trace via the **Explanation Facility**.

---

## 🕹️ Executing the System

To run the interactive prompt session, execute the control module from your command shell within the workspace path:

```bash
python main.py