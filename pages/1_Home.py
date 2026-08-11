import streamlit as st
import time

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="AI Smart Mask Monitoring",
    page_icon="😷",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# SESSION STATE
# ============================================================

if "welcome_shown" not in st.session_state:
    st.session_state.welcome_shown = False

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

    /* Main application background */
    .stApp {
        background: linear-gradient(
            135deg,
            #f8fafc 0%,
            #eef7ff 50%,
            #f0fdf4 100%
        );
    }

    /* Main content width */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }

    /* Animated title */
    .animated-title {
        animation: fadeInDown 1.2s ease;
    }

    @keyframes fadeInDown {
        0% {
            opacity: 0;
            transform: translateY(-25px);
        }

        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Floating emoji */
    .floating-icon {
        font-size: 70px;
        text-align: center;
        animation: float 3s ease-in-out infinite;
    }

    @keyframes float {
        0% {
            transform: translateY(0px);
        }

        50% {
            transform: translateY(-12px);
        }

        100% {
            transform: translateY(0px);
        }
    }

    /* Card animation */
    .card-animation {
        animation: fadeIn 1.4s ease;
    }

    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(15px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Button hover effect */
    .stButton > button {
        border-radius: 12px;
        font-weight: 600;
        transition: all 0.25s ease;
    }

    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0px 6px 18px rgba(0, 0, 0, 0.15);
    }

    /* Metric cards */
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.85);
        padding: 15px;
        border-radius: 15px;
        border: 1px solid #e2e8f0;
        box-shadow: 0px 4px 12px rgba(0, 0, 0, 0.05);
    }

</style>
""", unsafe_allow_html=True)

# ============================================================
# WELCOME ANIMATION
# ============================================================

if not st.session_state.welcome_shown:

    with st.spinner("🤖 Initializing AI Monitoring System..."):
        time.sleep(1)

    st.session_state.welcome_shown = True


# ============================================================
# HERO SECTION
# ============================================================

hero_left, hero_right = st.columns([3, 1])

with hero_left:

    st.markdown(
        '<div class="animated-title">',
        unsafe_allow_html=True
    )

    st.markdown(
        "# 😷 AI Smart Mask Monitoring System"
    )

    st.markdown(
        "### 🛡️ Intelligent Computer Vision for Safer Environments"
    )

    st.write(
        """
        Welcome to an AI-powered surveillance and safety monitoring
        platform designed to detect face-mask compliance automatically.

        Using **Deep Learning, TensorFlow and OpenCV**, the system can
        analyze images and real-time camera streams to identify whether
        a person is wearing a protective mask.
        """
    )

    st.markdown("</div>", unsafe_allow_html=True)

with hero_right:

    st.markdown(
        '<div class="floating-icon">😷</div>',
        unsafe_allow_html=True
    )

    st.success("🟢 AI System Ready")


# ============================================================
# QUICK ACTIONS
# ============================================================

st.subheader("🚀 Quick Actions")

action1, action2, action3 = st.columns(3)

with action1:

    if st.button(
        "🎥 Start Live Monitoring",
        use_container_width=True
    ):
        st.switch_page("pages/3_Webcam_Monitoring.py")

with action2:

    if st.button(
        "😷 Detect Mask",
        use_container_width=True
    ):
        st.switch_page("pages/2_Mask_Detection.py")

with action3:

    if st.button(
        "📊 Open Analytics",
        use_container_width=True
    ):
        st.switch_page("pages/4_Analytics.py")


# ============================================================
# SYSTEM OVERVIEW
# ============================================================

st.subheader("📌 System Overview")

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric(
        "🤖 AI Model",
        "Active",
        "Ready"
    )

with m2:
    st.metric(
        "🎥 Monitoring",
        "Real-Time",
        "Enabled"
    )

with m3:
    st.metric(
        "🔊 Voice Alerts",
        "Enabled",
        "Active"
    )

with m4:
    st.metric(
        "📊 Analytics",
        "Available",
        "Ready"
    )


# ============================================================
# FEATURES
# ============================================================

st.subheader("✨ Key Features")

f1, f2, f3 = st.columns(3)

with f1:

    with st.container(border=True):

        st.markdown("### 🧠 Deep Learning Detection")

        st.write(
            """
            A trained TensorFlow deep-learning model analyzes
            facial images and classifies mask usage automatically.
            """
        )

        st.info("🎯 Automated AI Classification")

with f2:

    with st.container(border=True):

        st.markdown("### 🎥 Real-Time Monitoring")

        st.write(
            """
            Monitor live camera feeds and detect mask compliance
            continuously using OpenCV computer vision.
            """
        )

        st.info("⚡ Live Detection")

with f3:

    with st.container(border=True):

        st.markdown("### 🔊 Intelligent Alerts")

        st.write(
            """
            Receive immediate voice notifications when the system
            detects a person without a protective mask.
            """
        )

        st.info("🚨 Instant Notification")


# ============================================================
# HOW IT WORKS
# ============================================================

st.subheader("⚙️ How the System Works")

steps = st.columns(5)

workflow = [
    ("📷", "Camera / Image", "Input"),
    ("👤", "Face Detection", "Locate Face"),
    ("🧠", "AI Model", "Analyze"),
    ("😷", "Classification", "Mask / No Mask"),
    ("🔊", "Alert & Report", "Respond")
]

for column, (icon, title, description) in zip(steps, workflow):

    with column:

        st.markdown(
            f"## {icon}"
        )

        st.markdown(
            f"**{title}**"
        )

        st.caption(description)


# ============================================================
# TECHNOLOGY STACK
# ============================================================

st.subheader("🛠️ Technology Stack")

tech1, tech2, tech3, tech4, tech5 = st.columns(5)

with tech1:
    st.info("🐍 **Python**")

with tech2:
    st.info("🧠 **TensorFlow**")

with tech3:
    st.info("👁️ **OpenCV**")

with tech4:
    st.info("📊 **Streamlit**")

with tech5:
    st.info("🤖 **Deep Learning**")


# ============================================================
# USE CASES
# ============================================================

st.subheader("🏢 Potential Use Cases")

u1, u2, u3, u4 = st.columns(4)

with u1:
    st.markdown("### 🏥 Healthcare")
    st.caption(
        "Monitor mask compliance in hospitals and healthcare facilities."
    )

with u2:
    st.markdown("### 🏭 Industrial")
    st.caption(
        "Support workplace safety monitoring in industrial environments."
    )

with u3:
    st.markdown("### 🏫 Educational")
    st.caption(
        "Monitor safety compliance in schools and educational institutions."
    )

with u4:
    st.markdown("### 🏢 Public Spaces")
    st.caption(
        "Assist automated safety monitoring in high-traffic environments."
    )


# ============================================================
# SYSTEM STATUS
# ============================================================

st.subheader("🟢 System Status")

status1, status2, status3 = st.columns(3)

with status1:
    st.success("🤖 AI Model — Loaded")

with status2:
    st.success("🎥 Detection Engine — Ready")

with status3:
    st.success("🔊 Alert System — Available")


# ============================================================
# CALL TO ACTION
# ============================================================

st.divider()

st.markdown(
    "## 🚀 Ready to Start Monitoring?"
)

st.write(
    """
    Start the live monitoring module to analyze camera input,
    detect mask compliance and receive real-time alerts.
    """
)

if st.button(
    "🎥 Launch AI Monitoring",
    use_container_width=True
):
    st.switch_page("pages/3_Webcam_Monitoring.py")


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "😷 AI Smart Mask Monitoring System • "
    "Powered by Python, TensorFlow, OpenCV & Streamlit"
)

st.caption(
    "🔐 AI-powered computer vision • ⚡ Real-time monitoring • 📊 Analytics"
)