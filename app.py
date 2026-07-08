import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("GEMINI_API_KEY tidak ditemukan pada file .env")
    st.stop()

client = genai.Client(api_key=api_key)

st.set_page_config(
    page_title="AI Email Writer",
    page_icon="📧",
    layout="centered"
)

st.title("📧 AI Email Writer")
st.write("Buat email profesional menggunakan Google Gemini AI.")

recipient = st.text_input(
    "Nama Penerima",
    placeholder="Contoh: Bapak Andi"
)

purpose = st.text_area(
    "Tujuan Email",
    placeholder="Contoh: Mengajukan izin tidak masuk kerja..."
)

style = st.selectbox(
    "Gaya Email",
    [
        "Formal",
        "Profesional",
        "Santai"
    ]
)

if st.button("✨ Buat Email"):

    if recipient.strip() == "" or purpose.strip() == "":
        st.warning("Lengkapi semua data terlebih dahulu.")
    else:

        prompt = f"""
Buatkan email dengan informasi berikut.

Penerima:
{recipient}

Tujuan:
{purpose}

Gaya:
{style}

Gunakan bahasa Indonesia yang baik, sopan, dan sesuai gaya yang dipilih.
"""

        with st.spinner("Sedang membuat email..."):

            try:

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                st.subheader("Hasil Email")

                st.success(response.text)

            except Exception as e:

                st.error(f"Terjadi kesalahan:\n{e}")