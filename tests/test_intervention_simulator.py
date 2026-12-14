
from modules.predictive_model import load_models
from modules.intervention_simulator import InterventionSimulator


def test_intervention_simulator():

    models = load_models()

    simulator = InterventionSimulator(
        models["random_forest"]
    )

    application = {
        "days_in_stage": 15,
        "previous_corrections": 3,
        "bank_verification": "Pending",
        "document_status": "Invalid",
        "missing_documents": 1,
        "application_stage": "Document Verification"
    }

    result = simulator.simulate(application)

    assert len(result["scenarios"]) == 3

    for scenario in result["scenarios"]:
        assert 0 <= scenario["simulated_risk"] <= 100
        assert "risk_reduction" in scenario
