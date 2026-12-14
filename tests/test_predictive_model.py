
import pytest

from modules.predictive_model import (
    load_models,
    predict_delay
)


@pytest.fixture(scope="module")
def models():
    return load_models()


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


def test_models_are_loaded(models):

    assert "decision_tree" in models
    assert "random_forest" in models


def test_prediction_returns_required_fields(models, sample_application):

    result = predict_delay(
        models["random_forest"],
        sample_application
    )

    assert "predicted_delay" in result
    assert "risk_score" in result


def test_prediction_is_boolean(models, sample_application):

    result = predict_delay(
        models["random_forest"],
        sample_application
    )

    assert isinstance(result["predicted_delay"], bool)


def test_risk_score_is_within_range(models, sample_application):

    result = predict_delay(
        models["random_forest"],
        sample_application
    )

    assert 0 <= result["risk_score"] <= 100


def test_invalid_input_is_rejected(models):

    invalid_application = {
        "days_in_stage": 15
    }

    with pytest.raises(Exception):
        predict_delay(
            models["random_forest"],
            invalid_application
        )
