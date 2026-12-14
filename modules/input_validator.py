
import math
from numbers import Real


class InputValidator:

    REQUIRED_FIELDS = {
        "days_in_stage",
        "previous_corrections",
        "bank_verification",
        "document_status",
        "missing_documents",
        "application_stage"
    }

    NUMERIC_FIELDS = [
        "days_in_stage",
        "previous_corrections",
        "missing_documents"
    ]

    ALLOWED_VALUES = {
        "bank_verification": ["Verified", "Pending"],
        "document_status": ["Valid", "Invalid"],
        "application_stage": [
            "Document Verification",
            "Processing",
            "Approval"
        ]
    }

    def validate(self, application):

        if not isinstance(application, dict):
            raise ValueError("Application must be a dictionary.")

        errors = []

        provided_fields = set(application.keys())

        missing_fields = self.REQUIRED_FIELDS - provided_fields
        unexpected_fields = provided_fields - self.REQUIRED_FIELDS

        if missing_fields:
            errors.append(
                f"Missing fields: {sorted(missing_fields)}"
            )

        if unexpected_fields:
            errors.append(
                f"Unexpected fields: {sorted(unexpected_fields)}"
            )

        # Validate numerical fields
        for field in self.NUMERIC_FIELDS:

            if field not in application:
                continue

            value = application[field]

            if (
                isinstance(value, bool)
                or not isinstance(value, Real)
                or not math.isfinite(value)
                or value < 0
                or not value.is_integer()
                if isinstance(value, float)
                else (
                    isinstance(value, bool)
                    or not isinstance(value, Real)
                    or value < 0
                )
            ):
                errors.append(
                    f"{field} must be a non-negative whole number."
                )

        # Validate categorical fields
        for field, allowed_values in self.ALLOWED_VALUES.items():

            if field not in application:
                continue

            if application[field] not in allowed_values:
                errors.append(
                    f"{field} must be one of {allowed_values}."
                )

        if errors:
            raise ValueError(
                "Invalid application data:\n- "
                + "\n- ".join(errors)
            )

        return application.copy()
