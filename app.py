
import streamlit as st

from services.welfareguard_engine import WelfareGuardEngine


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="WelfareGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# ---------------- CUSTOM STYLING ----------------

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
    }

    .main-title {
        font-size: 2.2rem;
        font-weight: 750;
        color: #17365D;
    }

    .subtitle {
        color: #64748b;
        font-size: 1rem;
    }

    .risk-card {
        background: white;
        padding: 22px;
        border-radius: 12px;
        border: 1px solid #e2e8f0;
    }

    .risk-number {
        font-size: 32px;
        font-weight: bold;
        color: #dc2626;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD ENGINE ----------------

@st.cache_resource
def load_engine():
    return WelfareGuardEngine()


engine = load_engine()


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">🛡️ WelfareGuard AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered early warning and corrective guidance '
    'for welfare application barriers.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ---------------- SIDEBAR INPUTS ----------------

st.sidebar.title("Application Details")

st.sidebar.write(
    "Enter the current application information."
)

with st.sidebar.form("application_form"):

    days_in_stage = st.number_input(
        "Days in current stage",
        min_value=0,
        max_value=365,
        value=15
    )

    previous_corrections = st.number_input(
        "Previous corrections",
        min_value=0,
        max_value=20,
        value=3
    )

    bank_verification = st.selectbox(
        "Bank verification",
        ["Verified", "Pending"]
    )

    document_status = st.selectbox(
        "Document status",
        ["Valid", "Invalid"]
    )

    missing_documents = st.number_input(
        "Missing documents",
        min_value=0,
        max_value=20,
        value=1
    )

    application_stage = st.selectbox(
        "Application stage",
        [
            "Document Verification",
            "Processing",
            "Approval"
        ]
    )

    submitted = st.form_submit_button(
        "Analyze Application",
        use_container_width=True
    )


# ---------------- ANALYSIS ----------------

if submitted:

    application = {
        "days_in_stage": days_in_stage,
        "previous_corrections": previous_corrections,
        "bank_verification": bank_verification,
        "document_status": document_status,
        "missing_documents": missing_documents,
        "application_stage": application_stage
    }

    try:

        with st.spinner("Analyzing application..."):

            result = engine.analyze_application(application)

        prediction = result["prediction"]
        risk_score = prediction["risk_score"]

        st.success("Application analysis completed.")

        # ---------------- PREDICTION ----------------

        st.subheader("1. Delay Risk Prediction")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Predicted Delay",
                "Yes" if prediction["predicted_delay"] else "No"
            )

        with col2:
            st.metric(
                "Delay Risk Score",
                f"{risk_score}%"
            )

        st.progress(
            min(max(float(risk_score) / 100, 0.0), 1.0)
        )

        # ---------------- SHAP EXPLANATION ----------------

        st.divider()

        st.subheader("2. SHAP Explanation")

        explanations = result["explanation"]

        if explanations:

            explanation_data = []

            for item in explanations:

                explanation_data.append({
                    "Feature": item["feature"],
                    "Value": item["value"],
                    "SHAP Value": item["shap_value"],
                    "Impact": item["impact"]
                })

            st.dataframe(
                explanation_data,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No explanation available.")

        # ---------------- DEPENDENCY ANALYSIS ----------------

        st.divider()

        st.subheader("3. Application Dependency Analysis")

        dependency = result["dependency_analysis"]

        st.write("**Identified Problems**")

        if dependency["problems"]:
            for problem in dependency["problems"]:
                st.warning(problem)
        else:
            st.success("No known problems identified.")

        st.write("**Root Causes**")

        if dependency["root_causes"]:
            for cause in dependency["root_causes"]:
                st.write(f"• {cause}")
        else:
            st.write("No root causes identified.")

        st.write("**Affected Stages**")

        if dependency["affected_stages"]:
            for stage in dependency["affected_stages"]:
                st.write(f"→ {stage}")
        else:
            st.write("No affected stages identified.")

        # ---------------- RECOMMENDATIONS ----------------

        st.divider()

        st.subheader("4. Corrective Recommendations")

        for recommendation in result["recommendations"]:
            st.info(recommendation)

        # ---------------- WHAT-IF SIMULATION ----------------

        st.divider()

        st.subheader("5. What-If Intervention Simulation")

        simulation = result.get("intervention_simulation")

        if simulation:

            st.write(
                "Compare the model's risk score after "
                "simulated corrective actions."
            )

            st.dataframe(
                simulation,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info(
                "Intervention simulation is not available."
            )

        st.caption(
            "Prototype using synthetic data. Predictions and "
            "simulations are experimental and are not verified "
            "MahaDBT processing outcomes."
        )

    except Exception as error:

        st.error(f"Analysis failed: {error}")


else:

    st.info(
        "Enter application details in the sidebar and click "
        "'Analyze Application' to begin."
    )

    st.subheader("How WelfareGuard AI Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🔍 Predict")
        st.write("Identify potential application delay risk.")

    with col2:
        st.markdown("### 🧠 Explain")
        st.write("Understand the factors influencing predictions.")

    with col3:
        st.markdown("### 💡 Recommend")
        st.write("Explore corrective actions and simulated outcomes.")
