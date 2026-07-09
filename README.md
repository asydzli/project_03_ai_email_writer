# Project 03 - AI Email Writer

AI Email Writer adalah aplikasi Streamlit untuk membuat draft email berdasarkan penerima, pengirim, tujuan email, dan gaya bahasa. Project ini menggunakan Google Gemini API melalui package `google-genai`.

## Fitur

- Input nama penerima
- Input nama pengirim
- Input tujuan email
- Pilihan gaya bahasa
- Pilihan panjang email
- Validasi input
- Error handling saat API gagal

## Teknologi

- Python 3.13+
- Streamlit
- Google Gemini API (`google-genai`)
- python-dotenv
- VS Code
- Virtual Environment

## Cara Menjalankan

1. Buat virtual environment.

```bash
python -m venv venv
```

2. Aktifkan virtual environment.

```bash
venv\Scripts\activate
```

3. Install dependency.

```bash
pip install -r requirements.txt
```

4. Buat file `.env` berdasarkan `.env.example`, lalu isi API key Gemini.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

5. Jalankan aplikasi.

```bash
streamlit run app.py
```

## Catatan

Jangan upload file `.env` ke repository. File tersebut sudah masuk ke `.gitignore`.
