
import pandas as pd


class InterventionSimulator:

    def __init__(self, model):
        self.model = model

    def calculate_risk(self, application):

        application_df = pd.DataFrame([application])

        probability = self.model.predict_proba(
            application_df
        )[0][1]

        return round(float(probability) * 100, 2)

    def simulate(self, application):

        original_risk = self.calculate_risk(application)

        scenarios = {
            "Correct Documents": {
                "document_status": "Valid",
                "missing_documents": 0
            },

            "Complete Bank Verification": {
                "bank_verification": "Verified"
            },

            "Both Interventions": {
                "document_status": "Valid",
                "missing_documents": 0,
                "bank_verification": "Verified"
            }
        }

        results = []

        for scenario_name, changes in scenarios.items():

            modified_application = application.copy()

            modified_application.update(changes)

            new_risk = self.calculate_risk(
                modified_application
            )

            results.append({
                "scenario": scenario_name,
                "original_risk": original_risk,
                "simulated_risk": new_risk,
                "risk_reduction": round(
                    original_risk - new_risk, 2
                )
            })

        return {
            "original_risk": original_risk,
            "scenarios": results
        }
