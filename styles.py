"""
Streamlit Churn Console Custom Styles Module.
Provides modular custom CSS styling for premium analyst dashboards.
"""

import streamlit as st

def inject_custom_styles():
    """Inject premium Outfit dark-theme glassmorphism CSS styling with responsive typography."""
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

        /* Limit main content width on large screens to prevent extreme horizontal stretching */
        .block-container {
            max-width: 1280px !important;
            padding-left: 2.5rem !important;
            padding-right: 2.5rem !important;
            padding-top: 3rem !important;
            padding-bottom: 3rem !important;
            margin: 0 auto !important;
        }

        html, body, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
            font-family: 'Outfit', sans-serif !important;
            background-color: #0b0f19 !important;
            color: #e2e8f0 !important;
            font-size: 16px !important;
        }

        /* Responsive typography and text sizes */
        p, span, li, td, th {
            font-size: 1.05rem !important;
            line-height: 1.6 !important;
        }

        .stMarkdown p {
            font-size: 1.05rem !important;
        }

        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: #0f172a !important;
            border-right: 1px solid #1e293b !important;
        }
        
        [data-testid="stSidebar"] .stMarkdown, [data-testid="stSidebar"] p {
            color: #94a3b8 !important;
            font-size: 0.95rem !important;
        }

        /* Widget Labels styling */
        label[data-testid="stWidgetLabel"] p {
            font-size: 1.1rem !important;
            font-weight: 500 !important;
            color: #cbd5e1 !important;
            margin-bottom: 4px !important;
        }

        /* Text inputs, selectboxes, and number inputs */
        .stTextInput>div>div>input, .stNumberInput>div>div>input, .stSelectbox>div>div>div {
            background-color: #1e293b !important;
            color: #f8fafc !important;
            border: 1px solid #334155 !important;
            border-radius: 8px !important;
            font-size: 1.05rem !important;
            padding: 10px 14px !important;
            height: auto !important;
        }

        /* Streamlit forms and containers */
        [data-testid="stForm"] {
            background-color: #111827 !important;
            border: 1px solid #1f2937 !important;
            border-radius: 12px !important;
            padding: 24px !important;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3) !important;
        }

        /* Clean modern buttons */
        .stButton>button {
            background: linear-gradient(135deg, #4f46e5 0%, #2563eb 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 12px 24px !important;
            font-size: 1.1rem !important;
            font-weight: 600 !important;
            letter-spacing: 0.5px !important;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2) !important;
            transition: all 0.3s ease !important;
            width: 100%;
        }

        .stButton>button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(37, 99, 235, 0.4) !important;
            background: linear-gradient(135deg, #6366f1 0%, #3b82f6 100%) !important;
        }
        
        .stDownloadButton>button {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 12px 24px !important;
            font-size: 1.1rem !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 12px rgba(16, 185, 129, 0.2) !important;
            transition: all 0.3s ease !important;
            width: 100%;
        }
        
        .stDownloadButton>button:hover {
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 20px rgba(16, 185, 129, 0.4) !important;
            background: linear-gradient(135deg, #34d399 0%, #10b981 100%) !important;
        }

        /* Glassmorphism styling for cards */
        .custom-card {
            background: rgba(30, 41, 59, 0.4) !important;
            border: 1px solid rgba(255, 255, 255, 0.05) !important;
            border-radius: 12px !important;
            padding: 24px !important;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2) !important;
            backdrop-filter: blur(8px) !important;
            margin-bottom: 20px !important;
        }

        .card-title {
            font-size: 1.3rem !important;
            font-weight: 600 !important;
            color: #f8fafc !important;
            margin-bottom: 12px !important;
            border-bottom: 1px solid #334155 !important;
            padding-bottom: 8px !important;
        }

        /* Custom risk card output styles */
        .risk-card {
            border-radius: 12px;
            padding: 24px;
            margin-top: 20px;
            border-left: 6px solid;
            background: rgba(30, 41, 59, 0.6);
            box-shadow: 0 4px 20px rgba(0,0,0,0.2);
        }

        .risk-low {
            border-left-color: #10b981;
            box-shadow: 0 4px 20px rgba(16, 185, 129, 0.1);
        }

        .risk-medium {
            border-left-color: #f59e0b;
            box-shadow: 0 4px 20px rgba(245, 158, 11, 0.1);
        }

        .risk-high {
            border-left-color: #ef4444;
            box-shadow: 0 4px 20px rgba(239, 68, 68, 0.1);
        }
        
        .risk-badge {
            display: inline-block;
            padding: 4px 12px;
            border-radius: 9999px;
            font-weight: 700;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        
        .badge-low {
            background-color: rgba(16, 185, 129, 0.15);
            color: #10b981;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }
        
        .badge-medium {
            background-color: rgba(245, 158, 11, 0.15);
            color: #f59e0b;
            border: 1px solid rgba(245, 158, 11, 0.3);
        }
        
        .badge-high {
            background-color: rgba(239, 68, 68, 0.15);
            color: #ef4444;
            border: 1px solid rgba(239, 68, 68, 0.3);
        }
        
        .login-title {
            text-align: center;
            font-size: 2rem;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 8px;
            background: linear-gradient(135deg, #a5b4fc 0%, #6366f1 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
    </style>
    """, unsafe_allow_html=True)
