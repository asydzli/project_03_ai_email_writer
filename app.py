import os

import streamlit as st
from dotenv import load_dotenv
from google import genai


MODEL_NAME = "gemini-2.5-flash"


def load_api_key() -> str | None:
    """Membaca API key Gemini dari file .env atau environment variable."""
    load_dotenv()
    return os.getenv("GEMINI_API_KEY")


def build_prompt(
    recipient: str,
    sender_name: str,
    purpose: str,
    tone: str,
    email_length: str,
) -> str:
    """Menyusun prompt email agar hasilnya lengkap dan sopan."""
    return f"""
Anda adalah asisten penulisan email profesional.

Buat email dalam bahasa Indonesia berdasarkan detail berikut:
- Nama penerima: {recipient}
- Nama pengirim: {sender_name}
- Tujuan email: {purpose}
- Gaya bahasa: {tone}
- Panjang email: {email_length}

Aturan output:
- Gunakan subject email yang relevan.
- Sertakan salam pembuka, isi email, penutup, dan nama pengirim.
- Tulis dengan bahasa yang sopan, jelas, dan mudah dipahami.
- Jangan menambahkan detail palsu seperti nomor telepon atau alamat.
"""


def write_email(api_key: str, prompt: str) -> str:
    """Mengirim prompt ke Gemini dan mengembalikan draft email."""
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
    )
    return response.text or ""


def main() -> None:
    st.set_page_config(
        page_title="AI Email Writer",
        page_icon="AI",
        layout="centered",
    )

    st.title("AI Email Writer")
    st.caption("Buat draft email yang sopan dan profesional dengan Google Gemini.")

    api_key = load_api_key()
    if not api_key:
        st.error("GEMINI_API_KEY belum ditemukan. Buat file .env dari .env.example.")
        st.stop()

    with st.sidebar:
        st.header("Pengaturan")
        tone = st.selectbox("Gaya bahasa", ["Formal", "Profesional", "Ramah", "Singkat"])
        email_length = st.selectbox("Panjang email", ["Pendek", "Sedang", "Detail"])
        st.info("Model: gemini-2.5-flash")

    with st.form("email_form"):
        recipient = st.text_input("Nama penerima", placeholder="Contoh: Bapak Andi")
        sender_name = st.text_input("Nama pengirim", placeholder="Contoh: Rina Putri")
        purpose = st.text_area(
            "Tujuan email",
            height=180,
            placeholder="Contoh: Mengajukan izin tidak masuk kerja karena ada urusan keluarga.",
        )
        submitted = st.form_submit_button("Buat Email")

    if submitted:
        clean_recipient = recipient.strip()
        clean_sender = sender_name.strip()
        clean_purpose = purpose.strip()

        if not clean_recipient or not clean_sender or not clean_purpose:
            st.warning("Lengkapi nama penerima, nama pengirim, dan tujuan email.")
            st.stop()

        if len(clean_purpose) < 20:
            st.warning("Tujuan email terlalu pendek. Jelaskan minimal 20 karakter.")
            st.stop()

        prompt = build_prompt(
            clean_recipient,
            clean_sender,
            clean_purpose,
            tone,
            email_length,
        )

        with st.spinner("Gemini sedang menulis email..."):
            try:
                result = write_email(api_key, prompt)
            except Exception as error:
                st.error(f"Terjadi error saat menghubungi Gemini: {error}")
                st.stop()

        if not result.strip():
            st.warning("Gemini tidak mengembalikan draft email. Coba lagi.")
            st.stop()

        st.subheader("Draft Email")
        st.markdown(result)


if __name__ == "__main__":
    main()
