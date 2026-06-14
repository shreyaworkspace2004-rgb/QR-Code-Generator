import streamlit as st
import qrcode
from PIL import Image
from pyzbar.pyzbar import decode
from io import BytesIO

st.set_page_config(
    page_title="QR Code Generator & Scanner",
    page_icon="📱",
    layout="centered"
)

st.title("📱 QR Code Generator & Scanner")

menu = st.sidebar.selectbox(
    "Choose Option",
    ["Generate QR Code", "Scan QR Code"]
)

# QR Generator
if menu == "Generate QR Code":

    st.subheader("Generate QR Code")

    data = st.text_input("Enter Text or URL")

    if st.button("Generate QR"):

        if data:

            qr = qrcode.make(data)

            img_buffer = BytesIO()
            qr.save(img_buffer, format="PNG")

            st.image(qr.get_image(), caption="Generated QR Code")

            st.download_button(
                label="Download QR Code",
                data=img_buffer.getvalue(),
                file_name="generated_qr.png",
                mime="image/png"
            )

        else:
            st.warning("Please enter text or URL.")

# QR Scanner
elif menu == "Scan QR Code":

    st.subheader("Scan QR Code")

    uploaded_file = st.file_uploader(
        "Upload QR Image",
        type=["png", "jpg", "jpeg"]
    )

    if uploaded_file:

        image = Image.open(uploaded_file)

        st.image(image, caption="Uploaded QR Code")

        result = decode(image)

        if result:

            decoded_text = result[0].data.decode("utf-8")

            st.success("QR Code Detected!")

            st.text_area(
                "Decoded Data",
                decoded_text,
                height=100
            )

        else:
            st.error("No QR Code Found!")