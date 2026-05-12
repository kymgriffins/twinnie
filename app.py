"""
Streamlit Bank Customer Churn Prediction System — analyst login and dashboard shell.
"""

import pickle

import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.exceptions import NotFittedError

# ---------------------------------------------------------------------------
# Page configuration (must be the first Streamlit command)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Customer Churn Prediction",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Load persisted artifacts (trained model and MinMaxScaler)
# ---------------------------------------------------------------------------
with open("best_model.pkl", "rb") as file:
    model = pickle.load(file)

with open("scaler.pkl", "rb") as file:
    scaler = pickle.load(file)

# ---------------------------------------------------------------------------
# Feature schema (aligned with training: City_* one-hot, no Geography_*)
# ---------------------------------------------------------------------------
# Input column order expected by the trained estimator (includes City_* from branches).
FEATURE_NAMES = [str(x) for x in getattr(model, "feature_names_in_", [])]
if not FEATURE_NAMES:
    raise RuntimeError(
        "Loaded model has no feature_names_in_. "
        "Retrain or re-pickle the model after fitting on a pandas DataFrame."
    )

# Numeric columns scaled with MinMaxScaler — order matches src/data_preprocessing.py.
SCALE_VARS = [
    "CreditScore",
    "EstimatedSalary",
    "Tenure",
    "Balance",
    "Age",
    "NumOfProducts",
]

# Default numeric values (same intent as prior defaults: CreditScore, Age, Tenure, …).
NUMERIC_DEFAULTS = {
    "CreditScore": 600,
    "Age": 30,
    "Tenure": 2,
    "Balance": 8000.0,
    "NumOfProducts": 2,
    "EstimatedSalary": 60000.0,
}

# City options inferred from the trained model (e.g. City_Nairobi -> "Nairobi").
CITY_DISPLAY_NAMES = sorted(
    {c.replace("City_", "") for c in FEATURE_NAMES if c.startswith("City_")}
)

# Hardcoded analyst credentials (internal demo / prototype use only)
_ANALYST_USERNAME = "admin"
_ANALYST_PASSWORD = "1234"


def render_feature_importance_dashboard() -> None:
    st.header("Feature Importance")
    # Load feature importance data from the Excel file
    feature_importance_df = pd.read_excel(
        "feature_importance.xlsx",
        usecols=["Feature", "Feature Importance Score"],
    )
    # Plot the feature importance bar chart
    fig = px.bar(
        feature_importance_df.sort_values(by="Feature Importance Score", ascending=False),
        x="Feature Importance Score",
        y="Feature",
        orientation="h",
        title="Feature Importance",
        labels={"Feature Importance Score": "Importance", "Feature": "Features"},
        width=400,  # Set custom width
        height=500,  # Set custom height
    )
    st.plotly_chart(fig)


def build_feature_dataframe(
    *,
    credit_score: float,
    age: float,
    tenure: float,
    balance: float,
    num_products: float,
    estimated_salary: float,
    city: str,
    gender: str,
    has_cr_card: int,
    is_active_member: int,
) -> pd.DataFrame:
    """
    Assemble a single-row DataFrame in the exact column order the model expects.
    Categoricals are encoded as 0/1 using City_*, Gender_*, HasCrCard_*, IsActiveMember_*.
    """
    row = {name: 0.0 for name in FEATURE_NAMES}

    row["CreditScore"] = float(credit_score)
    row["Age"] = float(age)
    row["Tenure"] = float(tenure)
    row["Balance"] = float(balance)
    row["NumOfProducts"] = float(num_products)
    row["EstimatedSalary"] = float(estimated_salary)

    city_col = f"City_{city}"
    if city_col not in row:
        raise ValueError(f"City '{city}' is not in the trained model's City_* columns.")
    row[city_col] = 1.0

    row["Gender_Female"] = 1.0 if gender == "Female" else 0.0
    row["Gender_Male"] = 1.0 if gender == "Male" else 0.0

    row["HasCrCard_0"] = 1.0 if has_cr_card == 0 else 0.0
    row["HasCrCard_1"] = 1.0 if has_cr_card == 1 else 0.0

    row["IsActiveMember_0"] = 1.0 if is_active_member == 0 else 0.0
    row["IsActiveMember_1"] = 1.0 if is_active_member == 1 else 0.0

    return pd.DataFrame([row], columns=FEATURE_NAMES)


def scale_numeric_features(X: pd.DataFrame) -> pd.DataFrame:
    """Apply the persisted MinMaxScaler to SCALE_VARS in training column order."""
    out = X.copy()
    ordered = [c for c in SCALE_VARS if c in out.columns]
    out[ordered] = scaler.transform(out[ordered].astype(float))
    return out


def render_churn_prediction_form() -> None:
    """Collect analyst inputs in the main area and run churn prediction."""
    st.subheader("Churn prediction inputs")
    st.caption(
        "Branch location uses **City** columns from the trained model (no Geography features)."
    )

    with st.form("churn_prediction_form"):
        c1, c2 = st.columns(2)
        with c1:
            credit_score = st.number_input(
                "Credit score",
                min_value=300,
                max_value=900,
                value=int(NUMERIC_DEFAULTS["CreditScore"]),
                step=1,
            )
            age = st.number_input(
                "Age",
                min_value=18,
                max_value=100,
                value=int(NUMERIC_DEFAULTS["Age"]),
                step=1,
            )
            tenure = st.number_input(
                "Tenure (years)",
                min_value=0,
                max_value=50,
                value=int(NUMERIC_DEFAULTS["Tenure"]),
                step=1,
            )
            balance = st.number_input(
                "Account balance",
                min_value=0.0,
                value=float(NUMERIC_DEFAULTS["Balance"]),
                step=100.0,
            )
        with c2:
            num_products = st.number_input(
                "Number of products",
                min_value=1,
                max_value=10,
                value=int(NUMERIC_DEFAULTS["NumOfProducts"]),
                step=1,
            )
            estimated_salary = st.number_input(
                "Estimated salary",
                min_value=0.0,
                value=float(NUMERIC_DEFAULTS["EstimatedSalary"]),
                step=500.0,
            )
            _default_city = (
                "Nairobi"
                if "Nairobi" in CITY_DISPLAY_NAMES
                else CITY_DISPLAY_NAMES[0]
            )
            city = st.selectbox(
                "City (branch)",
                options=CITY_DISPLAY_NAMES,
                index=CITY_DISPLAY_NAMES.index(_default_city),
            )
            gender = st.radio("Gender", options=["Female", "Male"], horizontal=True)
            has_cr_card = st.selectbox(
                "Has credit card",
                options=[0, 1],
                index=1,
                format_func=lambda x: "No" if x == 0 else "Yes",
            )
            is_active_member = st.selectbox(
                "Active member",
                options=[0, 1],
                index=1,
                format_func=lambda x: "No" if x == 0 else "Yes",
            )

        submitted = st.form_submit_button("Predict churn risk", type="primary")

    if not submitted:
        return

    try:
        X = build_feature_dataframe(
            credit_score=credit_score,
            age=age,
            tenure=tenure,
            balance=balance,
            num_products=num_products,
            estimated_salary=estimated_salary,
            city=city,
            gender=gender,
            has_cr_card=int(has_cr_card),
            is_active_member=int(is_active_member),
        )
        X_scaled = scale_numeric_features(X)
        churn_pred = int(model.predict(X_scaled)[0])
        churn_proba = float(model.predict_proba(X_scaled)[0, 1])
    except NotFittedError:
        st.error(
            "The saved MinMaxScaler is not fitted. Run `python save_fitted_scaler.py` "
            "or replace `scaler.pkl` with the scaler from training."
        )
        return
    except ValueError as exc:
        st.error(str(exc))
        return

    st.markdown("#### Result")
    label = "Churn (exit)" if churn_pred == 1 else "No churn"
    st.metric("Predicted class", label)
    st.metric("Estimated churn probability", f"{churn_proba:.1%}")


def init_session_state() -> None:
    """Initialize authentication-related session state keys."""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "just_logged_in" not in st.session_state:
        st.session_state.just_logged_in = False
    if "analyst_nav_page" not in st.session_state:
        st.session_state.analyst_nav_page = "Prediction"


def login() -> None:
    """
    Render the analyst login page: title, credentials, login button, and errors.
    On success, sets session state and triggers a rerun to show the main app.
    """
    st.title("Customer Churn Prediction")

    st.markdown(
        """
        <div style="max-width: 420px; margin: 0 auto; padding: 2rem 0;">
        """,
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("##### Analyst sign-in")
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")

        if st.button("Login", type="primary", use_container_width=True):
            if username == _ANALYST_USERNAME and password == _ANALYST_PASSWORD:
                st.session_state.logged_in = True
                st.session_state.just_logged_in = True
                st.rerun()
            else:
                st.error("Invalid username or password. Please try again.")

    st.markdown("</div>", unsafe_allow_html=True)


def main_app() -> None:
    """
    Main authenticated area: sidebar branding, logout, and dashboard welcome.
    `model` and `scaler` remain loaded at module scope for downstream churn UI.
    """
    st.sidebar.title("Analyst Panel")
    st.sidebar.markdown("---")
    if st.sidebar.button("Logout", use_container_width=True):
        # Full reset returns the user to the login experience
        st.session_state.clear()
        init_session_state()
        st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.markdown("**Navigation**")
    analyst_page = st.sidebar.radio(
        "Go to",
        options=["Prediction", "Feature importance"],
        key="analyst_nav_page",
    )

    if st.session_state.just_logged_in:
        st.success("Login successful.")
        st.session_state.just_logged_in = False

    st.title("Customer Churn Prediction")
    st.markdown("### Welcome Analyst")

    if analyst_page == "Prediction":
        render_churn_prediction_form()
    else:
        render_feature_importance_dashboard()


def run() -> None:
    """Application entry: session init, gate on login, then main dashboard."""
    init_session_state()

    if not st.session_state.logged_in:
        login()
        st.stop()

    main_app()


if __name__ == "__main__":
    run()
