
import numpy as np
import pandas as pd


def generate_dataset(n=1000, random_state=42):

    np.random.seed(random_state)

    data = pd.DataFrame({
        "days_in_stage": np.random.randint(1, 31, n),

        "previous_corrections": np.random.randint(0, 5, n),

        "bank_verification": np.random.choice(
            ["Verified", "Pending"], n, p=[0.7, 0.3]
        ),

        "document_status": np.random.choice(
            ["Valid", "Invalid"], n, p=[0.75, 0.25]
        ),

        "missing_documents": np.random.randint(0, 3, n),

        "application_stage": np.random.choice(
            ["Document Verification", "Processing", "Approval"], n
        )
    })

    # Synthetic rule for generating delay labels
    risk_score = (
        data["days_in_stage"] * 0.07
        + data["previous_corrections"] * 0.5
        + (data["bank_verification"] == "Pending") * 1.0
        + (data["document_status"] == "Invalid") * 1.2
        + data["missing_documents"] * 0.7
    )

    data["delay"] = (risk_score >= 3.0).astype(int)

    # Introduce 8% random label noise
    noise = np.random.random(n) < 0.08
    data.loc[noise, "delay"] = 1 - data.loc[noise, "delay"]

    return data


if __name__ == "__main__":

    dataset = generate_dataset()

    dataset.to_csv("data/synthetic_applications.csv", index=False)

    print("Synthetic dataset generated successfully.")
    print("Total records:", len(dataset))
    print("\nSample records:")
    print(dataset.head())
