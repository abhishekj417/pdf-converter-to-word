import streamlit as st
from pdf_to_word import pdf_to_word
import os

st.title("PDF to Word Converter")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is not None:
    # Save uploaded PDF to disk temporarily
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Convert PDF to Word
    output_path = "output.docx"
    pdf_to_word("temp.pdf", output_path)

    with open(output_path, "rb") as f:
        st.download_button(
            label="Download Word Document",
            data=f,
            file_name="converted.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )

    # Cleanup temp files
    os.remove("temp.pdf")
    os.remove(output_path)
