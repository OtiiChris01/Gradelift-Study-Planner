"""
GradeLift Study Planner
-----------------------
Landing page (initial project foundation).

Run with:  streamlit run app.py
"""

import streamlit as st

# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="GradeLift Study Planner",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# Brand colours
# ---------------------------------------------------------------------------
PURPLE = "#6D28D9"       # primary brand colour
PURPLE_DARK = "#5B21B6"  # hover state
LAVENDER = "#F3EEFF"     # soft accent background
LAVENDER_LINE = "#E4D9FB"  # soft accent border
TEXT_DARK = "#1F1B2E"
TEXT_MUTED = "#5F5B6E"

# ---------------------------------------------------------------------------
# Styling (CSS)
# ---------------------------------------------------------------------------
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="st-"], .stApp {{
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    .stApp {{
        background-color: #FFFFFF;
        color: {TEXT_DARK};
    }}

    /* Hide default Streamlit chrome */
    #MainMenu, footer, header {{ visibility: hidden; }}

    .block-container {{
        max-width: 760px;
        padding-top: 2.5rem;
        padding-bottom: 2rem;
    }}

    /* Hero */
    .hero {{
        background: {LAVENDER};
        border: 1px solid {LAVENDER_LINE};
        border-radius: 28px;
        padding: 2.5rem 1.75rem 1.75rem 1.75rem;
        text-align: center;
        margin-bottom: 1rem;
    }}
    .brand {{
        color: {PURPLE};
        font-weight: 700;
        font-size: 0.95rem;
        margin-bottom: 0.75rem;
    }}
    .hero h1 {{
        color: {TEXT_DARK};
        font-size: clamp(2rem, 6vw, 3rem);
        font-weight: 800;
        line-height: 1.15;
        margin: 0 0 0.75rem 0;
        padding: 0;
    }}
    .tagline {{
        color: {PURPLE};
        font-size: 1.1rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }}
    .intro {{
        color: {TEXT_MUTED};
        font-size: 1rem;
        line-height: 1.7;
        max-width: 580px;
        margin: 0 auto;
    }}

    /* Buttons */
    .stButton > button {{
        width: 100%;
        border-radius: 999px;
        padding: 0.7rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        transition: background-color 0.2s ease, border-color 0.2s ease;
    }}
    .stButton > button[kind="primary"] {{
        background-color: {PURPLE};
        border: 1px solid {PURPLE};
        color: #FFFFFF;
    }}
    .stButton > button[kind="primary"]:hover {{
        background-color: {PURPLE_DARK};
        border-color: {PURPLE_DARK};
        color: #FFFFFF;
    }}
    .stButton > button[kind="secondary"] {{
        background-color: #FFFFFF;
        border: 1.5px solid {PURPLE};
        color: {PURPLE};
    }}
    .stButton > button[kind="secondary"]:hover {{
        background-color: {LAVENDER};
        border-color: {PURPLE};
        color: {PURPLE_DARK};
    }}
    .stButton > button:focus-visible {{
        outline: 3px solid {LAVENDER_LINE};
        outline-offset: 2px;
    }}

    /* Section heading */
    .section-title {{
        color: {TEXT_DARK};
        font-size: 1.6rem;
        font-weight: 700;
        text-align: center;
        margin: 2.5rem 0 0.4rem 0;
    }}
    .section-sub {{
        color: {TEXT_MUTED};
        text-align: center;
        margin-bottom: 1.25rem;
    }}

    /* Benefit cards */
    div[class*="st-key-card"] {{
        background-color: #FFFFFF;
        border: 1px solid {LAVENDER_LINE};
        border-radius: 20px;
        padding: 1.25rem;
        height: 100%;
    }}
    .card-title {{
        color: {PURPLE};
        font-weight: 700;
        font-size: 1.05rem;
        margin-bottom: 0.4rem;
    }}
    .card-text {{
        color: {TEXT_MUTED};
        font-size: 0.95rem;
        line-height: 1.6;
        margin: 0;
    }}

    /* Footer */
    .footer {{
        border-top: 1px solid {LAVENDER_LINE};
        color: {TEXT_MUTED};
        font-size: 0.85rem;
        text-align: center;
        margin-top: 3rem;
        padding-top: 1.25rem;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Hero section
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="brand">GradeLift</div>
        <h1>GradeLift Study Planner</h1>
        <div class="tagline">Plan smarter. Study consistently. Make room for rest.</div>
        <p class="intro">
            Welcome. GradeLift Study Planner is a student-centred academic planning
            platform that helps university students organise their courses, manage
            their study materials, generate realistic study timetables and monitor
            their academic progress.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Call-to-action buttons (placeholders for now)
# ---------------------------------------------------------------------------
col_start, col_login = st.columns(2)

with col_start:
    if st.button("Get Started", type="primary", key="btn_get_started"):
        st.info("Sign-up is coming soon. This button is a placeholder for now.")

with col_login:
    if st.button("Login", type="secondary", key="btn_login"):
        st.info("Login is coming soon. This button is a placeholder for now.")

# ---------------------------------------------------------------------------
# Benefits section
# ---------------------------------------------------------------------------
st.markdown('<div class="section-title">Why students choose GradeLift</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-sub">Everything you need to stay on top of your studies, in one place.</div>',
    unsafe_allow_html=True,
)

benefits = [
    (
        "Organise your courses",
        "Keep every course, deadline and assessment together so nothing slips through the cracks.",
    ),
    (
        "Manage study materials",
        "Store and find your notes, readings and resources without searching through folders.",
    ),
    (
        "Realistic study timetables",
        "Build schedules that fit your week, with breaks and rest built in from the start.",
    ),
    (
        "Monitor your progress",
        "See how your studying is going over time and adjust before exams arrive.",
    ),
]

# Two cards per row; on narrow phone screens Streamlit stacks them automatically.
for row_start in range(0, len(benefits), 2):
    cols = st.columns(2)
    for offset, (title, text) in enumerate(benefits[row_start:row_start + 2]):
        index = row_start + offset
        with cols[offset]:
            with st.container(key=f"card_{index}"):
                st.markdown(
                    f'<div class="card-title">{title}</div><p class="card-text">{text}</p>',
                    unsafe_allow_html=True,
                )

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown(
    '<div class="footer">&copy; 2026 GradeLift Study Planner. All rights reserved.</div>',
    unsafe_allow_html=True,
)
