import streamlit as st

from config import APP_NAME, APP_TAGLINE
from components.styles import load_css
from services.visitor_analytics import record_visit


def render_sidebar():
    """Render the single, custom AirEngine Lab navigation sidebar."""
    with st.sidebar:
        st.markdown(
            f"""
            <div class="sidebar-brand">
                <div class="sidebar-brand-mark">AE</div>
                <div>
                    <div class="sidebar-brand-name">{APP_NAME}</div>
                    <div class="sidebar-brand-caption">ENGINEERING RESEARCH PORTAL</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption(APP_TAGLINE)
        st.divider()

        st.markdown('<div class="sidebar-section-label">RESEARCH</div>', unsafe_allow_html=True)
        st.page_link("app.py", label="Overview", icon=":material/home:")
        st.page_link("pages/1_Research_Overview.py", label="Research overview", icon=":material/menu_book:")
        st.page_link("pages/2_Performance_Calculator.py", label="Performance calculator", icon=":material/calculate:")
        st.page_link("pages/3_Experimental_Data.py", label="Experimental data", icon=":material/table_chart:")
        st.page_link("pages/4_Results_Analysis.py", label="Results & analysis", icon=":material/insights:")
        st.page_link("pages/5_Engine_Methodology.py", label="Engine methodology", icon=":material/build:")

        st.divider()
        st.markdown('<div class="sidebar-section-label">ACADEMIC</div>', unsafe_allow_html=True)
        st.page_link("pages/6_Publications.py", label="Publications", icon=":material/article:")
        st.page_link("pages/7_About.py", label="About", icon=":material/info:")

        st.divider()
        st.markdown(
            '<div class="sidebar-footnote">SOURCE-LED · RESEARCH-BASED<br>AirEngine Lab</div>',
            unsafe_allow_html=True,
        )


def render_header():
    """Render a compact page identity line without repeating the page title."""
    st.markdown(
        """
        <div class="portal-topline">
            <span class="portal-topline-dot"></span>
            MECHANICAL ENGINEERING <span class="topline-separator">/</span>
            COMPRESSED-AIR ENGINE RESEARCH
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer():
    """Render the common research-integrity footer."""
    st.markdown(
        """
        <div class="footer">
            <strong>AirEngine Lab</strong>
            <span>Research data are presented with source context. This portal does not
            replace the original thesis or journal publication.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def configure_page(page_title, page_icon="⚙️", page_key="overview"):
    """Apply shared page configuration, styling, navigation, and visit tracking."""
    st.set_page_config(
        page_title=f"{page_title} | {APP_NAME}",
        page_icon=page_icon,
        layout="wide",
        initial_sidebar_state="expanded",
    )
    load_css()
    render_sidebar()
    render_header()
    record_visit(page_key)
