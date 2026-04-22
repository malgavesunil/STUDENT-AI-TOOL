import streamlit as st
from openai import OpenAI
import PyPDF2
import os

# API Key
client = OpenAI(api_key=os.getenv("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"))

st.set_page_config(page_title="Smart Student AI", layout="centered")

st.title("🎓 Smart Student AI Tool")

# Input
user_input = st.text_area("📌 Enter topic or question:")
pdf_file = st.file_uploader("📄 Upload PDF (optional)", type=["pdf"])

pdf_text = ""
if pdf_file:
    reader = PyPDF2.PdfReader(pdf_file)
    for page in reader.pages:
        pdf_text += page.extract_text()

# Button
if st.button("🚀 Generate"):
    if not user_input and not pdf_text:
        st.warning("Enter topic or upload PDF")
    else:
        prompt = f"""
        Topic: {user_input}
        PDF: {pdf_text[:2000]}

        1. Explain simply
        2. Create notes
        3. Generate 5 quiz questions
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        st.write(response.choices[0].message.content)