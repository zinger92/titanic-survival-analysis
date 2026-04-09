import html
import streamlit as st
import base64
import os

# ======================================================
# App setup
# ======================================================

st.set_page_config(
                    page_title="Titanic Survival Analysis",
                    page_icon="🚢",
                    layout="wide"
                )

# ======================================================
# File paths
# ======================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PLOTS_DIR = os.path.join(BASE_DIR, "plots")

# ======================================================
# Load styles
# ======================================================

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ======================================================
# Chart renderer
# ======================================================

def render_chart(filename, title, featured=False):

    path = os.path.join(PLOTS_DIR, filename)

    with open(path, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    card_class = "chart-card"

    if featured:
        card_class = "chart-card featured"

    st.markdown(f"""
        <div class="{card_class}">
            <div class="chart-title">{title}</div>
            <div class="chart-divider"></div>
                <img src="data:image/png;base64,{encoded}" class="chart-img">
            </div>
        """, unsafe_allow_html=True)

# ======================================================
# Dashboard header
# ======================================================

st.markdown("""
<div class="header">
    <div class="header-title">Titanic Survival Analysis</div>
    <div class="header-subtitle">
        Who survived and why? Analysis based on passenger demographics, class, fare and family structure
    </div>
</div>
""", unsafe_allow_html=True)

# ======================================================
# Key metrics
# ======================================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-value">891</div>
        <div class="kpi-label">Total Passengers</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-value">38%</div>
        <div class="kpi-label">Survival Rate</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-value">74%</div>
        <div class="kpi-label">Female Survival</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-value">18%</div>
        <div class="kpi-label">Male Survival</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# ======================================================
# Demographics
# ======================================================

st.markdown("<div class='section-title'>Demographics</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    render_chart(
        "survival_rates_by_gender.png",
        "Survival Rate by Gender",
        featured=True
    )

with col2:
    render_chart(
        "survival_rates_by_age_group.png",
        "Survival Rate by Age Group"
    )

col3, col4 = st.columns(2)

with col3:
    render_chart(
        "age_distribution_by_survival_status_histogram.png",
        "Age Distribution by Survival Status"
    )

with col4:
    render_chart(
        "survival_rates_by_passenger_class_and_gender.png",
        "Survival Rate by Passenger Class and Gender"
    )

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# ======================================================
# # Class analysis
# ======================================================

st.markdown("<div class='section-title'>Class & Social Inequality</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    render_chart(
        "passenger_percent_by_passenger_class.png",
        "Passenger Distribution by Class"
    )

with col2:
    render_chart(
        "average_fare_by_passenger_class.png",
        "Average Fare by Passenger Class"
    )

render_chart(
    "solo_travelers_survival_by_passenger_class.png",
    "Solo Travelers Survival by Passenger Class"
)

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

# ======================================================
# Economic factors
# ======================================================

st.markdown("<div class='section-title'>Economic Factors</div>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    render_chart(
        "average_fare_by_survival_status.png",
        "Survival Rate by Average Fare"
    )

with col2:
    render_chart(
        "survival_rates_by_fare_category.png",
        "Survival Rate by Fare Categories"
    )

# ======================================================
# Family context
# ======================================================

st.markdown("<div class='section-title'>Family & Travel Context</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    render_chart(
        "survival_rates_by_travel_companionship.png",
        "Survival Rate by Travel Companionship"
    )

with col2:
    render_chart(
        "family_size_distribution.png",
        "Family Size Distribution"
    )

with col3:
    render_chart(
        "survival_rates_by_family_size.png",
        "Survival Rate by Family Size"
    )


# ======================================================
# Footer
# ======================================================

st.markdown("""
<div class="footer">
Titanic Survival Analysis Dashboard • Built with Streamlit
</div>
""", unsafe_allow_html=True)
