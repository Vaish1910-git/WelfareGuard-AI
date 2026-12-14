
from modules.predictive_model import load_models, predict_delay
from modules.dependency_intelligence import DependencyIntelligence
from modules.explainability import explain_decision_tree
from modules.intervention_simulator import InterventionSimulator
from modules.input_validator import InputValidator
from modules.explainability import explain_random_forest

class WelfareGuardEngine:

    def __init__(self):

        self.models = load_models()

        self.decision_tree = self.models["decision_tree"]
        self.random_forest = self.models["random_forest"]

        self.dependency_engine = DependencyIntelligence()

        self.intervention_simulator = InterventionSimulator(
            self.random_forest
        )

        # Initialize input validator
        self.input_validator = InputValidator()

    def analyze_application(self, application):

        # Validate before processing
        application = self.input_validator.validate(application)

        # Predict delay
        prediction = predict_delay(
            self.random_forest,
            application
        )

      
        explanation = explain_random_forest(
            self.random_forest,
            application
    )

        # Analyze dependencies
        dependency_result = self.dependency_engine.analyze(
            application
        )

        # Generate recommendations
        recommendations = []

        if application["bank_verification"] == "Pending":
            recommendations.append("Complete bank verification.")

        if application["document_status"] == "Invalid":
            recommendations.append(
                "Review and correct the invalid document."
            )

        if application["missing_documents"] > 0:
            recommendations.append(
                "Check and submit the missing documents."
            )

        if application["previous_corrections"] > 0:
            recommendations.append(
                "Review previous corrections to avoid repeated errors."
            )

        if not recommendations:
            recommendations.append(
                "No known corrective action identified."
            )

        # Simulate interventions
        intervention_result = self.intervention_simulator.simulate(
            application
        )

        return {
            "prediction": prediction,
            "explanation": explanation,
            "dependency_analysis": dependency_result,
            "recommendations": recommendations,
            "intervention_simulation": intervention_result
        }
        