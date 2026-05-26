"""
Streamlit Churn Console Authentication Module.
Provides secure console sign-in gate and session state lifecycle control.
"""

import streamlit as st

_ANALYST_USERNAME = "admin"
_ANALYST_PASSWORD = "1234"

def init_session_state() -> None:
    """Initialize security and navigation credentials inside the session state."""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "just_logged_in" not in st.session_state:
        st.session_state.just_logged_in = False
    if "analyst_nav_page" not in st.session_state:
        st.session_state.analyst_nav_page = "🔍 Customer Churn Predictor"


def login() -> None:
    """Render the sleek dark-themed analyst login gate interface."""
    # Center the login form using responsive columns
    col1, col2, col3 = st.columns([1, 1.5, 1])
    
    with col2:
        st.markdown('<div style="height: 6vh;"></div>', unsafe_allow_html=True)
        
        st.markdown("""
        <div style="text-align: center; margin-bottom: 8px;">
            <span style="font-size: 2.5rem; font-weight: 800; color: #3b82f6;">APEX</span>
            <span style="font-size: 2.5rem; font-weight: 300; color: #f8fafc; letter-spacing: 1px;">BANK</span>
        </div>
        <div class="login-title">Analyst Console Sign-in</div>
        <div style="text-align: center; font-size: 1rem; color: #94a3b8; margin-bottom: 24px;">
            Customer Retention & Civic Intelligence Portal
        </div>
        """, unsafe_allow_html=True)

        with st.form("login_form", clear_on_submit=False):
            username = st.text_input("Console Username", key="login_username")
            password = st.text_input("Security Access Code", type="password", key="login_password")
            
            st.markdown('<div style="height: 10px;"></div>', unsafe_allow_html=True)
            submitted = st.form_submit_button("Authenticate Security Credentials", type="primary")
            
            if submitted:
                if username == _ANALYST_USERNAME and password == _ANALYST_PASSWORD:
                    st.session_state.logged_in = True
                    st.session_state.just_logged_in = True
                    st.rerun()
                else:
                    st.error("Access Denied: Invalid Security Credentials.")
