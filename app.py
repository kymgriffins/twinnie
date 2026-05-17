"""
Streamlit Bank Customer Churn Prediction System — Premium Analyst Console.
Main Application Entry point & Routing Controller.
"""

import pickle
import streamlit as st
import styles
import auth
import components

# ---------------------------------------------------------------------------
# Page configuration (must be the first Streamlit command)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Apex Bank Churn Console",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------------------------
# Custom CSS injection for premium Outfit dark-theme aesthetics
# ---------------------------------------------------------------------------
styles.inject_custom_styles()

# ---------------------------------------------------------------------------
# Load persisted artifacts (trained model and MinMaxScaler)
# ---------------------------------------------------------------------------
@st.cache_resource
def load_assets():
    with open("best_model.pkl", "rb") as file:
        model = pickle.load(file)
    with open("scaler.pkl", "rb") as file:
        scaler = pickle.load(file)
    return model, scaler

try:
    model, scaler = load_assets()
except Exception as e:
    st.error(f"Failed to load machine learning assets: {str(e)}")
    st.stop()

# ---------------------------------------------------------------------------
# Feature schema and mapping constants
# ---------------------------------------------------------------------------
FEATURE_NAMES = [str(x) for x in getattr(model, "feature_names_in_", [])]
if not FEATURE_NAMES:
    raise RuntimeError(
        "Loaded model has no feature_names_in_. Retrain the model on a pandas DataFrame."
    )

SCALE_VARS = [
    "CreditScore",
    "EstimatedSalary",
    "Tenure",
    "Balance",
    "Age",
    "NumOfProducts",
]

NUMERIC_DEFAULTS = {
    "CreditScore": 600,
    "Age": 30,
    "Tenure": 2,
    "Balance": 8000.0,
    "NumOfProducts": 2,
    "EstimatedSalary": 60000.0,
}

CITY_DISPLAY_NAMES = sorted(
    {c.replace("City_", "") for c in FEATURE_NAMES if c.startswith("City_")}
)


def main_app() -> None:
    """Main authenticated console dashboard layout and routing logic."""
    st.sidebar.markdown(
        """
        <div style="text-align: center; margin: 15px 0 25px 0;">
            <span style="font-size: 1.75rem; font-weight: 800; color: #3b82f6;">APEX</span>
            <span style="font-size: 1.75rem; font-weight: 300; color: #f8fafc; letter-spacing: 0.5px;">BANK</span>
            <div style="font-size: 0.75rem; color: #94a3b8; margin-top: 4px;">CIVIC & RETENTION SUITE</div>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("<small style='color: #64748b;'>USER STATUS</small><br><b>🟢 Analyst Level 1 (admin)</b>", unsafe_allow_html=True)
    st.sidebar.markdown("---")
    st.sidebar.markdown("<small style='color: #64748b;'>NAVIGATION PORTALS</small>", unsafe_allow_html=True)
    
    analyst_page = st.sidebar.radio(
        "Page Portal Options",
        options=[
            "🔍 Customer Churn Predictor",
            "📂 Batch Predictions Portal",
            "📊 Feature & Model Insights",
            "📈 Model Performance Hub"
        ],
        key="analyst_nav_page",
        label_visibility="collapsed"
    )

    st.sidebar.markdown("---")
    if st.sidebar.button("Secure Console Logout"):
        st.session_state.clear()
        auth.init_session_state()
        st.rerun()

    if st.session_state.just_logged_in:
        st.success("Analyst credentials successfully authenticated. Session secure.")
        st.session_state.just_logged_in = False

    st.title("Customer Retention Intelligence Dashboard")
    st.markdown(f"**Apex Bank Retention Portal** &nbsp;/&nbsp; `{analyst_page.split()[-1]}`")
    st.markdown("---")

    if analyst_page == "🔍 Customer Churn Predictor":
        components.render_churn_prediction_form(
            model=model,
            scaler=scaler,
            feature_names=FEATURE_NAMES,
            scale_vars=SCALE_VARS,
            numeric_defaults=NUMERIC_DEFAULTS,
            city_display_names=CITY_DISPLAY_NAMES,
        )
    elif analyst_page == "📂 Batch Predictions Portal":
        components.render_batch_predictions_portal(
            model=model,
            scaler=scaler,
            feature_names=FEATURE_NAMES,
            scale_vars=SCALE_VARS,
        )
    elif analyst_page == "📊 Feature & Model Insights":
        components.render_feature_importance_dashboard()
    else:
        components.render_model_performance_hub()


def run() -> None:
    """Application entry."""
    auth.init_session_state()

    if not st.session_state.logged_in:
        auth.login()
        st.stop()

    main_app()


if __name__ == "__main__":
    run()
