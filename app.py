import streamlit as st

# Page configuration
st.set_page_config(
    page_title="DeepShield AI",
    page_icon="🛡️",
    layout="wide"
)

# Application title
st.title("🛡️ DeepShield AI")

st.subheader("AI-Powered Deepfake Detection")

st.write(
    "Upload an image to check it using our deepfake detection system."
)

st.divider()

# Image upload
st.header("Image Detection")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    st.image(
        uploaded_file,
        caption="Uploaded Image",
        width=400
    )

    st.info("Image uploaded successfully!")

    st.warning(
        "Detection model is not connected yet."
    )

else:
    st.write("Please upload an image to get started.")