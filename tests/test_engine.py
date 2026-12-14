
from services.welfareguard_engine import WelfareGuardEngine


def get_sample_application():
    return {
        "days_in_stage": 15,
        "previous_corrections": 3,
        "bank_verification": "Pending",
        "document_status": "Invalid",
        "missing_documents": 1,
        "application_stage": "Document Verification"
    }


def test_engine_returns_all_components():

    engine = WelfareGuardEngine()

    result = engine.analyze_application(
        get_sample_application()
    )

    assert "prediction" in result
    assert "explanation" in result
    assert "dependency_analysis" in result
    assert "recommendations" in result


def test_prediction_has_required_fields():

    engine = WelfareGuardEngine()

    result = engine.analyze_application(
        get_sample_application()
    )

    prediction = result["prediction"]

    assert "predicted_delay" in prediction
    assert "risk_score" in prediction

    assert isinstance(prediction["predicted_delay"], bool)
    assert 0 <= prediction["risk_score"] <= 100


def test_dependency_analysis():

    engine = WelfareGuardEngine()

    result = engine.analyze_application(
        get_sample_application()
    )

    dependencies = result["dependency_analysis"]

    assert "Bank Verification" in dependencies["problems"]
    assert "Document Verification" in dependencies["problems"]
    assert "Final Decision" in dependencies["affected_stages"]


def test_corrective_recommendations():

    engine = WelfareGuardEngine()

    result = engine.analyze_application(
        get_sample_application()
    )

    recommendations = result["recommendations"]

    assert len(recommendations) > 0
    assert any(
        "bank verification" in item.lower()
        for item in recommendations
    )
