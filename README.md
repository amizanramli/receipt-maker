# 📄 Koleksi Guru Kreatif — Invoice & Receipt Maker

A clean, professional Streamlit app for generating invoices and receipts as downloadable PDFs. Built for **Koleksi Guru Kreatif** educators and creative sellers.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- Toggle between **Invois** (Invoice) and **Resit** (Receipt) mode
- Live preview that updates as you type
- Add / remove line items dynamically
- Status badge — **PAID**, **UNPAID**, **PENDING**
- One-click **PDF download** (print-ready, A4)
- Pre-filled with Koleksi Guru Kreatif branding

---

## 🚀 Quick Start

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/koleksi-guru-kreatif-invoice.git
cd koleksi-guru-kreatif-invoice
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

---

## ☁️ Deploy to Streamlit Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**
3. Select your repo, branch `main`, file `app.py`
4. Click **Deploy** — done!

---

## 📁 Project Structure

```
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .streamlit/
│   └── config.toml         # Streamlit theme & server config
├── .gitignore
└── README.md
```

---

## 🛠️ Built With

- [Streamlit](https://streamlit.io) — UI framework
- [ReportLab](https://www.reportlab.com) — PDF generation

---

## 📬 Contact

**Koleksi Guru Kreatif**  
📧 koleksigurukreatif@gmail.com  
📞 +601139899305
