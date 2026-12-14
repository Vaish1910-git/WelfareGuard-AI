
import numpy as np
import pandas as pd
import shap


def explain_decision_tree(model, application):
    """
    Returns the decision rules followed by a Decision Tree
    for one application.
    """

    import pandas as pd

    preprocessor = model.named_steps["preprocessor"]
    classifier = model.named_steps["classifier"]

    application_df = pd.DataFrame([application])

    transformed = preprocessor.transform(application_df)

    feature_names = preprocessor.get_feature_names_out()
    tree = classifier.tree_

    path = classifier.decision_path(transformed)

    node_indices = path.indices[
        path.indptr[0]:path.indptr[1]
    ]

    explanations = []

    for node in node_indices:

        feature_index = tree.feature[node]

        # Leaf nodes have no splitting feature
        if feature_index == -2:
            continue

        feature_name = feature_names[feature_index]
        threshold = tree.threshold[node]
        actual_value = float(transformed[0, feature_index])

        condition = "<=" if actual_value <= threshold else ">"

        # Make feature names easier to read
        readable_name = (
            feature_name
            .replace("remainder__", "")
            .replace("categorical__", "")
        )

        explanations.append({
            "feature": readable_name,
            "value": actual_value,
            "condition": condition,
            "threshold": round(float(threshold), 3)
        })

    return explanations


def explain_random_forest(model, application):
    """
    Explains a Random Forest prediction using SHAP.
    Positive SHAP values increase predicted delay risk.
    Negative SHAP values decrease predicted delay risk.
    """

    preprocessor = model.named_steps["preprocessor"]
    classifier = model.named_steps["classifier"]

    application_df = pd.DataFrame([application])

    transformed = preprocessor.transform(application_df)

    # Convert sparse matrix to dense if necessary
    if hasattr(transformed, "toarray"):
        transformed = transformed.toarray()

    feature_names = preprocessor.get_feature_names_out()

    # Explain the actual Random Forest classifier
    explainer = shap.TreeExplainer(classifier)

    shap_values = explainer.shap_values(transformed)

    # Extract SHAP values for class 1 (delay)
    if isinstance(shap_values, list):
        values = np.asarray(shap_values[1])[0]

    else:
        shap_values = np.asarray(shap_values)

        if shap_values.ndim == 3:
            values = shap_values[0, :, 1]
        elif shap_values.ndim == 2:
            values = shap_values[0]
        else:
            raise ValueError("Unexpected SHAP output shape.")

    explanations = []

    for index, shap_value in enumerate(values):

        feature_name = feature_names[index]

        readable_name = (
            feature_name
            .replace("remainder__", "")
            .replace("categorical__", "")
        )

        if shap_value > 0:
            direction = "Increases delay risk"
        elif shap_value < 0:
            direction = "Decreases delay risk"
        else:
            direction = "No contribution"

        explanations.append({
            "feature": readable_name,
            "feature_value": float(transformed[0, index]),
            "shap_value": round(float(shap_value), 5),
            "direction": direction
        })

    # Show strongest contributions first
    explanations.sort(
        key=lambda item: abs(item["shap_value"]),
        reverse=True
    )

    return explanations
