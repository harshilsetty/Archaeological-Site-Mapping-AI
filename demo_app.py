import streamlit as st
from ultralytics import YOLO
from PIL import Image
import tempfile

# 🔥 Load your trained model
model = YOLO(r"C:\Users\HARSHIL SOMISETTY\Desktop\demo\best.pt")

# 🎨 Page config
st.set_page_config(page_title="Archaeological Site Detection AI", layout="centered")

st.title("🏛️ Archaeological Site Detection AI")
st.write("Upload a satellite image to detect ruins, vegetation, boulders, etc.")

# 📤 Upload
uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(image, caption="Uploaded Image", use_container_width=True)

    # 💾 Save temp file with extension (IMPORTANT)
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp_file:
        image.save(temp_file.name)
        temp_path = temp_file.name

    # 🚀 Detect button
    if st.button("🔍 Detect Archaeological Features"):

        with st.spinner("Analyzing image..."):

            results = model(temp_path)

            output = results[0].plot()

            st.image(output, caption="Detection Result", use_container_width=True)

            st.success("Detection completed ✅")