
import pytest

from modules.input_validator import InputValidator


@pytest.fixture
def validator():
    return InputValidator()


@pytest.fixture
def valid_application():
    return {
        "days_in_stage": 15,
        "previous_corrections": 3,
        "bank_verification": "Pending",
        "document_status": "Invalid",
        "missing_documents": 1,
        "application_stage": "Document Verification"
    }


def test_valid_application(validator, valid_application):

    result = validator.validate(valid_application)

    assert result == valid_application


def test_missing_field(validator, valid_application):

    valid_application.pop("days_in_stage")

    with pytest.raises(ValueError, match="Missing fields"):
        validator.validate(valid_application)


def test_negative_numeric_value(validator, valid_application):

    valid_application["days_in_stage"] = -5

    with pytest.raises(ValueError, match="non-negative"):
        validator.validate(valid_application)


def test_string_in_numeric_field(validator, valid_application):

    valid_application["previous_corrections"] = "three"

    with pytest.raises(ValueError, match="non-negative"):
        validator.validate(valid_application)


def test_invalid_category(validator, valid_application):

    valid_application["bank_verification"] = "Unknown"

    with pytest.raises(ValueError, match="bank_verification"):
        validator.validate(valid_application)


def test_unexpected_field(validator, valid_application):

    valid_application["applicant_name"] = "Test"

    with pytest.raises(ValueError, match="Unexpected fields"):
        validator.validate(valid_application)


def test_boolean_not_accepted_as_number(validator, valid_application):

    valid_application["days_in_stage"] = True

    with pytest.raises(ValueError, match="non-negative"):
        validator.validate(valid_application)


def test_non_dictionary_input(validator):

    with pytest.raises(ValueError, match="dictionary"):
        validator.validate([])
