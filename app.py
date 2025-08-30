import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

st.set_page_config(page_title="Meme Generator", page_icon="🔥", layout="centered")

st.title("🔥 Meme Generator")
st.write("Upload an image and add your caption below.")

# Upload image
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    draw = ImageDraw.Draw(image)

    # User input for meme text
    top_text = st.text_input("Top Text", "When AI takes your job...")
    bottom_text = st.text_input("Bottom Text", "But gives you a startup idea 💡")

    # Choose font size
    font_size = st.slider("Font Size", 20, 80, 40)

    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()

    # Add text to image
    width, height = image.size
    draw.text((width/2, 10), top_text, font=font, fill="white", anchor="ma")
    draw.text((width/2, height - 50), bottom_text, font=font, fill="white", anchor="ma")

    # Show final meme
    st.image(image, caption="Generated Meme", use_column_width=True)

    # Download option
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    byte_im = buf.getvalue()
    st.download_button("Download Meme", byte_im, "meme.png", "image/png")
