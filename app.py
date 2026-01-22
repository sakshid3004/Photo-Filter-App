import streamlit as st
from PIL import Image, ImageEnhance, ImageFilter
import numpy as np

# basic page settings
st.set_page_config(page_title="Photo Filter App", page_icon="📷")

# app title
st.title("📷 Photo Filter App")
st.write("This is a simple photo editing app made using Python and Streamlit.")

# sidebar for controls
st.sidebar.title("Controls")

# image upload
uploaded_file = st.sidebar.file_uploader("Upload Image", type=["jpg", "png", "jpeg"])

# sliders for image adjustments
st.sidebar.subheader("Adjust Image")
brightness = st.sidebar.slider("Brightness", 0.5, 2.0, 1.0)
contrast = st.sidebar.slider("Contrast", 0.5, 2.0, 1.0)
sharpness = st.sidebar.slider("Sharpness", 0.5, 3.0, 1.0)
saturation = st.sidebar.slider("Saturation", 0.0, 2.0, 1.0)

# filter selection
st.sidebar.subheader("Filters")
filter_type = st.sidebar.selectbox(
    "Select Filter",
    ["None", "Black & White", "Sepia", "Blur", "Edge Detect"]
)

# function to apply filters
# this function takes an image and applies selected filters
def apply_filters(img):
    # apply basic enhancements
    img = ImageEnhance.Brightness(img).enhance(brightness)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Sharpness(img).enhance(sharpness)
    img = ImageEnhance.Color(img).enhance(saturation)

    # apply selected filter
    if filter_type == "Black & White":
        img = img.convert("L").convert("RGB")

    elif filter_type == "Sepia":
        img_array = np.array(img)
        r = (0.393 * img_array[:, :, 0] + 0.769 * img_array[:, :, 1] + 0.189 * img_array[:, :, 2])
        g = (0.349 * img_array[:, :, 0] + 0.686 * img_array[:, :, 1] + 0.168 * img_array[:, :, 2])
        b = (0.272 * img_array[:, :, 0] + 0.534 * img_array[:, :, 1] + 0.131 * img_array[:, :, 2])
        sepia_img = np.stack([r, g, b], axis=2)
        sepia_img = np.clip(sepia_img, 0, 255).astype(np.uint8)
        img = Image.fromarray(sepia_img)

    elif filter_type == "Blur":
        img = img.filter(ImageFilter.GaussianBlur(2))

    elif filter_type == "Edge Detect":
        img = img.filter(ImageFilter.FIND_EDGES)

    return img

# main area
if uploaded_file is not None:
    original_img = Image.open(uploaded_file)
    edited_img = apply_filters(original_img)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(original_img, use_column_width=None)


    with col2:
        st.subheader("Edited Image")
        st.image(edited_img, use_column_width=None)


    # download option
    st.download_button(
        "Download Edited Image",
        data=edited_img.tobytes(),
        file_name="edited_image.png",
        mime="image/png"
    )
else:
    st.info("Please upload an image from the sidebar to start.")
