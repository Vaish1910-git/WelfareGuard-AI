
import pytest

from modules.dependency_intelligence import DependencyIntelligence


@pytest.fixture
def engine():
    return DependencyIntelligence()


def test_pending_bank_verification(engine):

    application = {
        "bank_verification": "Pending",
        "document_status": "Valid",
        "missing_documents": 0
    }

    result = engine.analyze(application)

    assert "Bank Verification" in result["problems"]
    assert "Application Processing" in result["affected_stages"]


def test_invalid_documents(engine):

    application = {
        "bank_verification": "Verified",
        "document_status": "Invalid",
        "missing_documents": 1
    }

    result = engine.analyze(application)

    assert "Document Verification" in result["problems"]
    assert "Final Decision" in result["affected_stages"]


def test_no_identified_problems(engine):

    application = {
        "bank_verification": "Verified",
        "document_status": "Valid",
        "missing_documents": 0
    }

    result = engine.analyze(application)

    assert result["problems"] == []
    assert result["root_causes"] == []
    assert result["affected_stages"] == []


def test_both_problems_detected(engine):

    application = {
        "bank_verification": "Pending",
        "document_status": "Invalid",
        "missing_documents": 1
    }

    result = engine.analyze(application)

    assert len(result["problems"]) == 2
    assert "Bank Verification" in result["problems"]
    assert "Document Verification" in result["problems"]
