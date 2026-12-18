"""Step 2: turn raw OCR text into structured fields (income certificate)."""

import re
from datetime import datetime


def _first_match(pattern: str, text: str):
    """Return the first captured group of `pattern`, or None."""
    match = re.search(pattern, text, flags=re.IGNORECASE)
    return match.group(1).strip() if match else None


def _parse_indian_amount(raw: str):
    """'3,80,000/-' -> 380000 (keeps only the digits)."""
    digits = re.sub(r"[^\d]", "", raw or "")
    return int(digits) if digits else None


def _parse_date(raw: str):
    """'12/08/2026' -> datetime.date, or None if it isn't a valid date."""
    if not raw:
        return None
    raw = raw.replace("-", "/").replace(".", "/")
    try:
        return datetime.strptime(raw, "%d/%m/%Y").date()
    except ValueError:
        return None


def extract_income_certificate(text: str) -> dict:
    """Find the key fields in the OCR text of an income certificate."""

    # Make the text easier to search: collapse line breaks and extra spaces
    flat = re.sub(r"\s+", " ", text)

    # Name: the words after "certify that Shri/Smt." up to "S/o" or "D/o"
    name = _first_match(
        r"certify that\s+(?:Shri|Smt|Sri|Mr|Ms|Miss)[./]*(?:\s*/?\s*(?:Smt|Shri)\.?)?\s+"
        r"([A-Za-z ]+?)\s+(?:[SDW]\s*[/|]\s*o|[SDW][io1]o|Son|Daughter)\b",
        flat,
    )

    # Father's name: after S/o or D/o (the OCR may misread the "/" or "o"),
    # up to the comma
    father = _first_match(
        r"(?:S\s*/\s*o|D\s*/\s*o|D\S{0,2}o)\s*[/|]?\s*(?:D\s*/\s*o|D\S{0,2}o)?\s+"
        r"([A-Z][A-Za-z ]+?)\s*,",
        flat,
    )

    income_raw = _first_match(
        r"annual\s+income\s+of\s+(?:Rs\.?|INR|₹)?\s*([\d,]+)", flat
    )

    issue_raw = _first_match(
        r"date\s+of\s+issue\s*[:\-]?\s*(\d{1,2}[/\-.]\d{1,2}[/\-.]\d{4})", flat
    )

    return {
        "name": name,
        "father_name": father,
        "annual_income": _parse_indian_amount(income_raw),
        "issue_date": _parse_date(issue_raw),
        "certificate_no": _first_match(
            r"certificate\s+no\.?\s*[:\-]?\s*([A-Z0-9/\-]+)", flat
        ),
        "financial_year": _first_match(r"financial\s+year\s+(\d{4}\s*-\s*\d{2,4})", flat),
        "issuing_authority": _first_match(
            r"issuing\s+authority\s*[:\-]?\s*(.+)$", flat
        ),
    }