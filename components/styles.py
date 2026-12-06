import streamlit as st


def load_css():
    """Load the shared AirEngine Lab visual design system (light academic theme)."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

        :root {
            --page: #F5F7FA;
            --surface: #FFFFFF;
            --surface-soft: #EEF3F8;
            --ink: #14263A;
            --ink-soft: #3F5266;
            --muted: #6B7C8E;
            --teal: #0E7C86;
            --teal-deep: #0A5E66;
            --teal-soft: #E3F3F4;
            --gold: #B8892B;
            --line: #DCE4EC;
            --shadow: 0 1px 2px rgba(20, 38, 58, 0.05), 0 8px 24px rgba(20, 38, 58, 0.06);
        }

        html, body, [class*="css"] {
            font-family: "DM Sans", sans-serif;
        }

        h1, h2, h3, h4 {
            font-family: "Manrope", sans-serif;
            color: var(--ink);
            letter-spacing: -0.02em;
        }

        p, li {
            color: var(--ink-soft);
            line-height: 1.7;
        }

        .stApp {
            color: var(--ink);
            background: var(--page);
        }

        [data-testid="stAppViewContainer"] {
            background: transparent;
        }

        .block-container {
            max-width: 1280px;
            padding-top: 1.7rem;
            padding-bottom: 3.2rem;
        }

        .block-container h2, .block-container h3 {
            margin-top: 2.1rem;
            margin-bottom: 0.9rem;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: var(--surface);
            border-right: 1px solid var(--line);
        }

        section[data-testid="stSidebar"] > div,
        section[data-testid="stSidebar"] [data-testid="stSidebarContent"] {
            background: transparent;
        }

        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] label {
            color: var(--ink-soft);
        }

        .sidebar-brand {
            display: flex;
            align-items: center;
            gap: 0.75rem;
            padding: 0.35rem 0 0.45rem;
        }

        .sidebar-brand-mark {
            display: flex;
            align-items: center;
            justify-content: center;
            width: 2.65rem;
            height: 2.65rem;
            flex: 0 0 2.65rem;
            border-radius: 12px;
            color: #FFFFFF;
            background: linear-gradient(145deg, var(--teal), var(--teal-deep));
            font-family: "Manrope", sans-serif;
            font-size: 0.95rem;
            font-weight: 800;
            letter-spacing: 0.02em;
        }

        .sidebar-brand-name {
            color: var(--ink);
            font-family: "Manrope", sans-serif;
            font-size: 1.05rem;
            font-weight: 800;
            letter-spacing: -0.03em;
        }

        .sidebar-brand-caption {
            margin-top: 0.16rem;
            color: var(--teal);
            font-size: 0.58rem;
            font-weight: 700;
            letter-spacing: 0.11em;
        }

        .sidebar-section-label {
            margin: 0.2rem 0 0.55rem;
            color: var(--muted);
            font-size: 0.65rem;
            font-weight: 700;
            letter-spacing: 0.15em;
        }

        .sidebar-footnote {
            color: var(--muted);
            font-size: 0.65rem;
            line-height: 1.8;
            letter-spacing: 0.055em;
        }

        section[data-testid="stSidebar"] [data-testid="stPageLink"] a {
            min-height: 2.65rem;
            padding: 0.48rem 0.65rem;
            border: 1px solid transparent;
            border-radius: 10px;
            color: var(--ink-soft) !important;
            transition: background 160ms ease, border-color 160ms ease;
        }

        section[data-testid="stSidebar"] [data-testid="stPageLink"] a:hover {
            background: var(--surface-soft);
            color: var(--ink) !important;
        }

        section[data-testid="stSidebar"] [data-testid="stPageLink"] a[aria-current="page"] {
            background: var(--teal-soft);
            border-color: rgba(14, 124, 134, 0.25);
            color: var(--teal-deep) !important;
            font-weight: 600;
        }

        hr {
            border-color: var(--line);
        }

        .portal-topline {
            display: flex;
            align-items: center;
            gap: 0.48rem;
            margin: 0.1rem 0 1.35rem;
            color: var(--muted);
            font-size: 0.66rem;
            font-weight: 700;
            letter-spacing: 0.13em;
        }

        .portal-topline-dot {
            width: 0.42rem;
            height: 0.42rem;
            border-radius: 50%;
            background: var(--teal);
        }

        .topline-separator {
            color: var(--gold);
        }

        /* Hero (uses div, not h1, so Streamlit heading styles cannot override colours) */
        .hero {
            position: relative;
            overflow: hidden;
            padding: clamp(1.7rem, 4vw, 3.4rem);
            border: 1px solid var(--line);
            border-radius: 24px;
            background:
                radial-gradient(circle at 92% 10%, rgba(14, 124, 134, 0.12), transparent 36%),
                linear-gradient(135deg, #FFFFFF 0%, #F1F7F9 100%);
            box-shadow: var(--shadow);
        }

        .eyebrow {
            color: var(--teal);
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 0.16em;
        }

        .hero-title {
            margin: 0.85rem 0 1rem;
            color: var(--ink);
            font-family: "Manrope", sans-serif;
            font-size: clamp(2.2rem, 4.6vw, 4rem);
            font-weight: 800;
            letter-spacing: -0.03em;
            line-height: 1.08;
        }

        .hero-title span {
            color: var(--teal);
        }

        .hero p {
            max-width: 720px;
            color: var(--ink-soft);
            font-size: 1.03rem;
        }

        .hero-note {
            margin-top: 1.45rem;
            padding-left: 0.85rem;
            border-left: 2px solid var(--gold);
            color: var(--muted);
            font-size: 0.84rem;
        }

        .metric-card, .feature-card {
            border: 1px solid var(--line);
            border-radius: 16px;
            background: var(--surface);
            box-shadow: var(--shadow);
        }

        .metric-card {
            min-height: 142px;
            padding: 1.25rem;
        }

        .metric-value {
            color: var(--ink);
            font-family: "Manrope", sans-serif;
            font-size: 2rem;
            font-weight: 800;
        }

        .metric-unit {
            margin-left: 0.3rem;
            color: var(--teal);
            font-size: 1rem;
            font-weight: 700;
        }

        .metric-label {
            margin-top: 0.25rem;
            color: var(--ink);
            font-weight: 600;
        }

        .metric-note {
            margin-top: 0.2rem;
            color: var(--muted);
            font-size: 0.8rem;
        }

        .feature-card {
            min-height: 180px;
            margin-bottom: 0.9rem;
            padding: 1.25rem;
            transition: transform 160ms ease, border-color 160ms ease;
        }

        .feature-card:hover {
            transform: translateY(-2px);
            border-color: rgba(14, 124, 134, 0.45);
        }

        .feature-number {
            color: var(--gold);
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.12em;
        }

        .feature-card h3 {
            margin: 0.55rem 0;
            color: var(--ink);
            font-size: 1.12rem;
        }

        .feature-card p {
            color: var(--ink-soft);
            font-size: 0.91rem;
        }

        div[data-testid="stMetric"] {
            padding: 1rem;
            border: 1px solid var(--line);
            border-radius: 13px;
            background: var(--surface);
            box-shadow: var(--shadow);
        }

        div[data-testid="stMetric"] label {
            color: var(--muted);
        }

        div[data-testid="stMetric"] [data-testid="stMetricValue"] {
            color: var(--ink);
        }

        .stButton > button, .stDownloadButton > button, .stLinkButton > a {
            border: 1px solid var(--teal);
            border-radius: 10px;
            background: var(--teal);
            color: #FFFFFF;
            transition: background 160ms ease, border-color 160ms ease;
        }

        .stButton > button:hover, .stDownloadButton > button:hover,
        .stLinkButton > a:hover {
            border-color: var(--teal-deep);
            background: var(--teal-deep);
            color: #FFFFFF;
        }

        .stMarkdown a {
            color: var(--teal) !important;
        }

        [data-testid="stDataFrame"], [data-testid="stTable"] {
            overflow: hidden;
            border: 1px solid var(--line);
            border-radius: 12px;
        }

        [data-testid="stPlotlyChart"] {
            padding: 0.5rem;
            border: 1px solid var(--line);
            border-radius: 14px;
            background: var(--surface);
        }

        [data-testid="stAlert"] {
            border-radius: 12px;
        }

        .footer {
            display: flex;
            flex-wrap: wrap;
            gap: 0.4rem 0.8rem;
            margin-top: 3rem;
            padding: 1.15rem 0 0.25rem;
            border-top: 1px solid var(--line);
            color: var(--muted);
            font-size: 0.78rem;
        }

        .footer strong {
            color: var(--ink-soft);
        }

        /* Keep the Streamlit toolbar minimal and suppress the deploy control. */
        [data-testid="stAppDeployButton"] {
            display: none !important;
        }

        @media (max-width: 768px) {
            .block-container {
                padding: 1.15rem 1rem 2rem;
            }

            .portal-topline {
                flex-wrap: wrap;
                font-size: 0.58rem;
            }

            .hero {
                border-radius: 18px;
            }

            .metric-card, .feature-card {
                min-height: auto;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
