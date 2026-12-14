
import pytest

from services.welfareguard_engine import WelfareGuardEngine


@pytest.fixture(scope="module")
def engine():
    return WelfareGuardEngine()


@pytest.fixture
def sample_application():
    return {
        "days_in_stage": 15,
        "previous_corrections": 3,
        "bank_verification": "Pending",
        "document_status": "Invalid",
        "missing_documents": 1,
        "application_stage": "Document Verification"
    }


def test_engine_returns_all_components(engine, sample_application):

    result = engine.analyze_application(sample_application)

    assert "prediction" in result
    assert "explanation" in result
    assert "dependency_analysis" in result
    assert "recommendations" in result


def test_prediction_is_generated(engine, sample_application):

    result = engine.analyze_application(sample_application)

    assert isinstance(result["prediction"]["predicted_delay"], bool)
    assert 0 <= result["prediction"]["risk_score"] <= 100


def test_explanation_is_generated(engine, sample_application):

    result = engine.analyze_application(sample_application)

    assert isinstance(result["explanation"], list)
    assert len(result["explanation"]) > 0


def test_dependencies_are_identified(engine, sample_application):

    result = engine.analyze_application(sample_application)

    problems = result["dependency_analysis"]["problems"]

    assert "Bank Verification" in problems
    assert "Document Verification" in problems


def test_recommendations_are_generated(engine, sample_application):

    result = engine.analyze_application(sample_application)

    assert len(result["recommendations"]) > 0


def test_missing_fields_are_rejected(engine):

    invalid_application = {
        "days_in_stage": 15,
        "previous_corrections": 3
    }

    with pytest.raises(ValueError):
        engine.analyze_application(invalid_application)
