import streamlit as st


def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background: #5865F2 !important;
            }

            /* Student and Teacher cards */
            .stApp div[data-testid="stColumn"] {
                background-color: #E0E3FF !important;
                padding: 2.5rem !important;
                border-radius: 3rem !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background: #E0E3FF !important;
                color: #172B2B !important;
            }
        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100;200;300;400;500;600;700;800;900&display=swap');

            /* Hide Streamlit top bar and footer */
            #MainMenu, footer, header {
                visibility: hidden;
            }

            /* Main content spacing */
            .block-container {
                padding-top: 1.5rem !important;
            }

            /* Main app title and headings */
            h1, h2 {
                font-family: 'Outfit', sans-serif !important;
                font-weight: 800 !important;
                letter-spacing: -1px !important;
                line-height: 1.1 !important;
                margin-bottom: 0.5rem !important;
            }

            h1 {
                font-size: 3.5rem !important;
                color: #FFFFFF !important;
            }

            h2 {
                font-size: 2rem !important;
                color: #172B2B !important;
            }

            /* Other text */
            h3, h4, p, label {
                font-family: 'Outfit', sans-serif !important;
            }

            /* Default buttons */
            .stButton button {
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: #FFFFFF !important;
                padding: 10px 20px !important;
                border: none !important;
                font-family: 'Outfit', sans-serif !important;
                font-weight: 600 !important;
                transition: transform 0.25s ease-in-out !important;
            }

            /* Secondary buttons */
            .stButton button[kind="secondary"] {
                background-color: #EB459E !important;
                color: #FFFFFF !important;
            }

            /* Tertiary buttons */
            .stButton button[kind="tertiary"] {
                background-color: #172B2B !important;
                color: #FFFFFF !important;
            }

            /* Hover effect */
            .stButton button:hover {
                transform: scale(1.05);
            }
        </style>
    """, unsafe_allow_html=True)
