
import streamlit as st

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="DeepShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #E2E8F0;
}

.subtitle {
    color: #94A3B8;
    font-size: 16px;
}

.section-box {
    background-color: #172033;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #29364D;
    margin-bottom: 15px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🛡️ DeepShield AI")

    st.caption("Digital Threat Intelligence")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Image Detection",
            "Video Detection",
            "About Project"
        ]
    )

    st.divider()

    st.caption("DeepShield AI | Hackathon Prototype")

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to DeepShield AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Detect digital deception with explainable AI.</p>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Detection Workspace")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            '<div class="section-box">'
            '<h3>🖼️ Image Detection</h3>'
            '<p>Upload an image to check for possible manipulation.</p>'
            '</div>',
            unsafe_allow_html=True
        )

        if st.button("Open Image Detection", use_container_width=True):
            st.session_state["page"] = "Image Detection"
            st.rerun()

    with col2:
        st.markdown(
            '<div class="section-box">'
            '<h3>🎥 Video Detection</h3>'
            '<p>Prepare video analysis to identify suspicious frames.</p>'
            '</div>',
            unsafe_allow_html=True
        )

        if st.button("Open Video Detection", use_container_width=True):
            st.session_state["page"] = "Video Detection"
            st.rerun()

    st.info(
        "The AI detection model will be connected during team integration."
    )

# ---------------- IMAGE DETECTION ----------------

elif page == "Image Detection":

    st.title("🖼️ Image Detection")

    st.write("Upload an image for deepfake analysis.")

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        st.image(
            uploaded_file,
            caption="Uploaded Image",
            width=450
        )

        if st.button("Analyse Image", use_container_width=True):

            st.warning(
                "AI model is not connected yet. "
                "No authenticity result has been generated."
            )

# ---------------- VIDEO DETECTION ----------------

elif page == "Video Detection":

    st.title("🎥 Video Detection")

    st.write(
        "Upload a video to prepare it for frame-by-frame analysis."
    )

    video_file = st.file_uploader(
        "Choose a video",
        type=["mp4", "mov", "avi"]
    )

    if video_file is not None:

        st.video(video_file)

        st.info(
            "Video processing module will be connected during integration."
        )

# ---------------- ABOUT PROJECT ----------------

elif page == "About Project":

    st.title("About DeepShield AI")

    st.write("""
    DeepShield AI is an explainable AI-powered tool designed
    to detect deepfake images and videos.

    It uses deep learning and computer vision to identify
    potential facial manipulations and highlight suspicious regions.

    **Project objectives:**
    - Identify possible image manipulations.
    - Analyse video frames.
    - Display understandable detection results.
    - Provide visual explanations using explainable AI.
    """)

    st.divider()

    st.caption("DeepShield AI | Digital Threat Intelligence")
