
from services.welfareguard_engine import WelfareGuardEngine


def main():

    application = {
        "days_in_stage": 15,
        "previous_corrections": 3,
        "bank_verification": "Pending",
        "document_status": "Invalid",
        "missing_documents": 1,
        "application_stage": "Document Verification"
    }

    engine = WelfareGuardEngine()

    result = engine.analyze_application(application)

    print("\n========== WELFAREGUARD AI ==========")

    print("\nPREDICTION")
    print(result["prediction"])

    print("\nSHAP EXPLANATION")

    for item in result["explanation"]:
        print(
            f'{item["feature"]}: '
            f'Value={item["feature_value"]}, '
            f'SHAP={item["shap_value"]}, '
            f'{item["direction"]}'
        )

    print("\nDEPENDENCY ANALYSIS")

    for key, value in result["dependency_analysis"].items():
        print(f"{key}: {value}")

    print("\nCORRECTIVE RECOMMENDATIONS")

    for recommendation in result["recommendations"]:
        print("-", recommendation)

    print("\nWHAT-IF INTERVENTION SIMULATION")

    simulation = result["intervention_simulation"]

    print("Original Risk:", simulation["original_risk"], "%")

    for scenario in simulation["scenarios"]:
        print("\nScenario:", scenario["scenario"])
        print("Simulated Risk:", scenario["simulated_risk"], "%")
        print("Risk Reduction:", scenario["risk_reduction"], "%")


if __name__ == "__main__":
    main()
