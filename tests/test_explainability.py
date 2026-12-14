
from modules.predictive_model import load_models
from modules.explainability import explain_random_forest


def test_random_forest_explanation():

    models = load_models()

    application = {
        "days_in_stage": 15,
        "previous_corrections": 3,
        "bank_verification": "Pending",
        "document_status": "Invalid",
        "missing_documents": 1,
        "application_stage": "Document Verification"
    }

    explanation = explain_random_forest(
        models["random_forest"],
        application
    )

    assert len(explanation) > 0

    for item in explanation:
        assert "feature" in item
        assert "shap_value" in item
        assert "direction" in item

    shap_values = [
        item["shap_value"] for item in explanation
    ]

    assert shap_values == sorted(
        shap_values,
        key=abs,
        reverse=True
    )
