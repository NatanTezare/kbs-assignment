# main.py
from knowledge_base import FACTS_SCHEMA, RULES

class LoanInferenceEngine:
    def __init__(self):
        self.rules = RULES
        self.known_facts = set()
        self.explanation_log = []

    def gather_user_inputs(self):
        print("\n--- Loan Approval Advisor: Data Entry ---")
        print("Type 'y' for Yes, or 'n' for No.")
        
        for fact in FACTS_SCHEMA:
            # Clean up the variable names for the user prompt
            readable_fact = fact.replace("_", " ").title()
            while True:
                response = input(f"Is it true that: {readable_fact}? (y/n): ").strip().lower()
                if response in ['y', 'n']:
                    if response == 'y':
                        self.known_facts.add(fact)
                    break
                print("Invalid input. Please type 'y' or 'n'.")

    def forward_chain(self):
        print("\n--- Processing Application ---")
        new_facts_inferred = True
        conclusions = []

        # Loop through rules until no new facts are discovered (multi-step reasoning)
        while new_facts_inferred:
            new_facts_inferred = False
            for rule in self.rules:
                # If all conditions in the 'if' clause are met, and the conclusion is not yet known
                if all(condition in self.known_facts for condition in rule["if"]) and rule["then"] not in self.known_facts:
                    self.known_facts.add(rule["then"])
                    new_facts_inferred = True
                    
                    # Log for the Explanation Facility
                    trigger_reasons = ", ".join(rule["if"])
                    log_entry = f"Triggered {rule['name']}: Because [{trigger_reasons}], inferred -> {rule['then']}"
                    self.explanation_log.append(log_entry)
                    
                    if "CONCLUSION:" in rule["then"]:
                        conclusions.append(rule["then"])

        return conclusions

    def run_system(self):
        self.gather_user_inputs()
        conclusions = self.forward_chain()
        
        print("\n=== SYSTEM EXPLANATION FACILITY ===")
        if not self.explanation_log:
            print("No rules were triggered based on the inputs provided.")
        else:
            for log in self.explanation_log:
                print(log)
                
        print("\n=== FINAL RECOMMENDATION ===")
        if conclusions:
            for c in conclusions:
                print(f"✅ {c}")
        else:
            print("⚠️ CONCLUSION: Manual Review Required (Data does not strictly match Approve/Deny/Co-Sign thresholds)")

if __name__ == "__main__":
    engine = LoanInferenceEngine()
    engine.run_system()