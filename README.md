# WelfareGuard AI

WelfareGuard AI is a prototype that helps identify potential delays and barriers in welfare applications. It predicts delay risk from application details and presents explanations and possible corrective actions.

> **Prototype notice:** The predictive models are trained on synthetic data. Predictions and intervention simulations are experimental and are not verified MahaDBT processing outcomes. Do not use them as a substitute for official guidance or decisions.

## Features

- Predicts whether an application may be delayed and estimates its delay risk.
- Explains prediction factors using SHAP values.
- Identifies application dependencies, root causes, and affected stages.
- Suggests corrective actions for missing or invalid documents and pending bank verification.
- Compares simulated risk after selected interventions.
- Validates application fields before analysis.

## Requirements

- Python
- The project dependencies: Streamlit, pandas, NumPy, scikit-learn, joblib, SHAP, and NetworkX
- pytest to run the test suite

Install the dependencies from the repository root:

```bash
python -m pip install streamlit pandas numpy scikit-learn joblib shap networkx pytest
```

## Run the application

From the repository root, start the Streamlit interface:

```bash
python -m streamlit run app.py
```

Open the local URL printed by Streamlit. Enter the application details in the sidebar and select **Analyze Application** to see the prediction, explanation, dependency analysis, recommendations, and intervention scenarios.

The trained models are loaded from `models/predictive_models.joblib`; run the app from the repository root so this relative path resolves correctly.

## Run tests

```bash
python -m pytest
```

## Train the models

The repository includes a pre-trained model file. To regenerate and evaluate the models using the project's synthetic data generator:

```bash
python -m modules.predictive_model
```

This trains decision-tree and random-forest classifiers, prints evaluation metrics, and saves the models to `models/predictive_models.joblib`.

To regenerate the synthetic CSV dataset:

```bash
python -m data.generate_dataset
```

## Project structure

```text
app.py                              Streamlit application
main.py                             Command-line example
data/generate_dataset.py            Synthetic dataset generator
data/synthetic_applications.csv     Generated synthetic data
models/predictive_models.joblib      Pre-trained classifiers
modules/                            Prediction, validation, explanations,
                                    dependency analysis, and simulations
services/welfareguard_engine.py     Analysis orchestration
tests/                              Automated tests
```
