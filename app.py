import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Industrial Safety Monitoring",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# THEME STATE
# ============================================================

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.title("Industrial Vision")
    st.caption("PPE Safety Monitoring")

    st.divider()

    st.subheader("Display")

    if st.session_state.dark_mode:

        if st.button("☀️ White Mode", use_container_width=True):
            st.session_state.dark_mode = False
            st.rerun()

    else:

        if st.button("⬛ Black Mode", use_container_width=True):
            st.session_state.dark_mode = True
            st.rerun()


# ============================================================
# THEME
# ============================================================

if st.session_state.dark_mode:

    background = "#111111"
    text = "#F5F5F5"
    secondary = "#B0B0B0"
    surface = "#1B1B1B"
    border = "#383838"

else:

    background = "#FFFFFF"
    text = "#202020"
    secondary = "#666666"
    surface = "#F7F7F7"
    border = "#D9D9D9"


# ============================================================
# SIMPLE THEME CSS
# ============================================================

st.markdown(
    f"""
    <style>

    .stApp {{
        background-color: {background};
    }}

    .block-container {{
        max-width: 1350px;
        padding-top: 35px;
        padding-bottom: 40px;
    }}

    h1, h2, h3, h4 {{
        color: {text} !important;
    }}

    p {{
        color: {secondary};
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# HEADER
# ============================================================

st.title("Industrial Safety Monitoring")

st.caption(
    "AI-powered Personal Protective Equipment monitoring system"
)

st.divider()


# ============================================================
# LIVE MONITORING
# ============================================================

st.subheader("Live Monitoring")

st.write(
    "Monitor workplace PPE compliance using the integrated "
    "computer vision system."
)


# ============================================================
# MONITORING AREA
# ============================================================

camera_column, information_column = st.columns(
    [2, 1],
    gap="large",
)


# ============================================================
# CAMERA SECTION
# ============================================================

with camera_column:

    st.subheader("Camera Monitoring")

    with st.container(border=True):

        st.write("### Camera Ready")

        st.caption(
            "Webcam monitoring is ready for operation."
        )

        st.write("")

        if st.button(
            "Open Webcam Monitoring",
            type="primary",
            use_container_width=True,
        ):

            st.switch_page(
                "pages/3_Webcam_Monitoring.py"
            )


# ============================================================
# DETECTION INFORMATION
# ============================================================

with information_column:

    st.subheader("Detection Information")

    st.write("**Detection Model**")
    st.caption("Mask Classifier")

    st.divider()

    st.write("**Input Source**")
    st.caption("Webcam")

    st.divider()

    st.write("**Processing**")
    st.caption("Real-Time")

    st.divider()

    st.write("**Analytics**")
    st.caption("Available")


# ============================================================
# SAFETY INFORMATION
# ============================================================

st.divider()

st.subheader("Safety Information")

st.info(
    "This application assists with workplace PPE compliance "
    "monitoring. It is intended to support, not replace, "
    "established workplace safety procedures."
)


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Industrial Vision  |  PPE Compliance Monitoring  |  Version 1.0"
)