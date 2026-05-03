import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.pdfgen import canvas
from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate
import io
from datetime import date, datetime
import re

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Koleksi Guru Kreatif — Invoice & Receipt Maker",
    page_icon="📄",
    layout="wide",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #f7f5f0;
}

h1, h2, h3 {
    font-family: 'DM Serif Display', serif !important;
}

.main-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.8rem;
    color: #1a1a2e;
    letter-spacing: -0.5px;
    margin-bottom: 0;
}

.sub-title {
    font-family: 'DM Sans', sans-serif;
    font-size: 1rem;
    color: #6b6b80;
    font-weight: 300;
    margin-top: 4px;
}

.brand-badge {
    display: inline-block;
    background: #1a1a2e;
    color: #f0c040;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    padding: 5px 14px;
    border-radius: 20px;
    margin-bottom: 12px;
}

.section-header {
    font-family: 'DM Serif Display', serif;
    font-size: 1.3rem;
    color: #1a1a2e;
    border-bottom: 2px solid #f0c040;
    padding-bottom: 6px;
    margin-bottom: 16px;
}

.preview-box {
    background: white;
    border-radius: 12px;
    padding: 32px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.08);
    border: 1px solid #e8e4dc;
}

.inv-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 24px;
}

.inv-title {
    font-family: 'DM Serif Display', serif;
    font-size: 2.2rem;
    color: #1a1a2e;
    font-weight: 700;
    letter-spacing: -1px;
}

.paid-badge {
    background: #1a1a2e;
    color: #f0c040;
    padding: 6px 18px;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.unpaid-badge {
    background: #fff3cd;
    color: #856404;
    border: 1.5px solid #f0c040;
    padding: 6px 18px;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
}

.inv-meta {
    font-size: 0.85rem;
    color: #6b6b80;
    text-align: right;
}

.inv-from {
    font-size: 0.88rem;
    color: #333;
    line-height: 1.6;
}

.inv-from strong {
    font-size: 1rem;
    color: #1a1a2e;
    display: block;
}

.inv-to-label {
    font-size: 0.72rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #aaa;
    font-weight: 600;
}

.inv-to-name {
    font-family: 'DM Serif Display', serif;
    font-size: 1.5rem;
    color: #1a1a2e;
    margin: 4px 0;
}

.inv-to-detail {
    font-size: 0.85rem;
    color: #6b6b80;
}

.inv-school {
    font-size: 0.85rem;
    color: #3a7bd5;
    font-style: italic;
}

.divider {
    border: none;
    border-top: 1px solid #e8e4dc;
    margin: 20px 0;
}

.item-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.88rem;
}

.item-table th {
    background: #f7f5f0;
    color: #6b6b80;
    font-size: 0.72rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    font-weight: 600;
    padding: 10px 12px;
    text-align: left;
}

.item-table th:last-child, .item-table td:last-child {
    text-align: right;
}

.item-table th:nth-child(2), .item-table td:nth-child(2),
.item-table th:nth-child(3), .item-table td:nth-child(3) {
    text-align: center;
}

.item-table td {
    padding: 14px 12px;
    border-bottom: 1px solid #f0ede6;
    color: #333;
}

.item-table td:first-child {
    font-weight: 500;
    color: #1a1a2e;
}

.totals-section {
    display: flex;
    justify-content: flex-end;
    margin-top: 16px;
}

.totals-box {
    width: 260px;
    font-size: 0.88rem;
}

.totals-row {
    display: flex;
    justify-content: space-between;
    padding: 6px 0;
    color: #6b6b80;
    border-bottom: 1px solid #f0ede6;
}

.totals-row.grand {
    font-family: 'DM Serif Display', serif;
    font-size: 1.4rem;
    color: #1a1a2e;
    border: none;
    padding-top: 12px;
    font-weight: 700;
}

.inv-footer {
    margin-top: 32px;
    padding: 14px 20px;
    background: #f7f5f0;
    border-radius: 8px;
    border: 1px dashed #d4cfc5;
    font-size: 0.78rem;
    color: #999;
    text-align: center;
    letter-spacing: 0.3px;
}

.contact-row {
    display: flex;
    justify-content: center;
    gap: 24px;
    margin-top: 10px;
    font-size: 0.8rem;
    color: #6b6b80;
}

.stDownloadButton > button {
    background: #1a1a2e !important;
    color: #f0c040 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    border: none !important;
    padding: 12px 28px !important;
    border-radius: 8px !important;
    width: 100% !important;
    font-size: 0.92rem !important;
}

.stDownloadButton > button:hover {
    background: #2d2d4e !important;
    transform: translateY(-1px);
}

.stSelectbox label, .stTextInput label, .stNumberInput label, .stDateInput label, .stTextArea label {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.85rem !important;
    font-weight: 500 !important;
    color: #444 !important;
}

div[data-testid="stForm"] {
    background: white;
    padding: 24px;
    border-radius: 12px;
    border: 1px solid #e8e4dc;
}

.item-row-container {
    background: #faf9f6;
    border: 1px solid #e8e4dc;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# ─── Session State ──────────────────────────────────────────────────────────────
if "line_items" not in st.session_state:
    st.session_state.line_items = [
        {"description": "Modul Transisi Bahasa Arab Tahun 1", "price": 20.00, "qty": 1}
    ]

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="brand-badge">✦ Koleksi Guru Kreatif</div>', unsafe_allow_html=True)
st.markdown('<div class="main-title">Invoice & Receipt Maker</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Hasilkan invois & resit profesional dalam beberapa saat</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ─── Layout ────────────────────────────────────────────────────────────────────
left, right = st.columns([1.1, 1], gap="large")

# ══════════════════════════════════════════════════════════════════════════════
# LEFT — INPUT FORM
# ══════════════════════════════════════════════════════════════════════════════
with left:

    # Doc type
    st.markdown('<div class="section-header">Jenis Dokumen</div>', unsafe_allow_html=True)
    doc_type = st.radio("Jenis", ["Invois", "Resit"], horizontal=True, label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)

    # Seller info
    st.markdown('<div class="section-header">Maklumat Penjual</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    seller_name   = c1.text_input("Nama Perniagaan", value="Koleksi Guru Kreatif")
    seller_email  = c2.text_input("E-mel", value="koleksigurukreatif@gmail.com")
    seller_phone  = c1.text_input("Telefon", value="+601139899305")
    seller_extra  = c2.text_input("Laman Web / Lain-lain", value="")

    st.markdown("<br>", unsafe_allow_html=True)

    # Invoice meta
    st.markdown('<div class="section-header">Maklumat Invois</div>', unsafe_allow_html=True)
    c3, c4 = st.columns(2)
    inv_number = c3.text_input("No. Invois / Resit", value="BTBA01")
    inv_date   = c4.date_input("Tarikh", value=date(2026, 1, 6))
    status     = c3.selectbox("Status", ["PAID", "UNPAID", "PENDING"])

    st.markdown("<br>", unsafe_allow_html=True)

    # Buyer info
    st.markdown('<div class="section-header">Maklumat Pembeli</div>', unsafe_allow_html=True)
    c5, c6 = st.columns(2)
    buyer_name   = c5.text_input("Nama Pembeli", value="Ku Ainun Wardah Bt Ku Fazilah")
    buyer_school = c6.text_input("Sekolah / Organisasi", value="Sek Keb Felda Chuping")
    buyer_phone  = c5.text_input("Telefon Pembeli", value="01126472384")
    buyer_email  = c6.text_input("E-mel Pembeli", value="")

    st.markdown("<br>", unsafe_allow_html=True)

    # Items
    st.markdown('<div class="section-header">Butiran Produk / Perkhidmatan</div>', unsafe_allow_html=True)

    for i, item in enumerate(st.session_state.line_items):
        with st.container():
            st.markdown(f'<div class="item-row-container">', unsafe_allow_html=True)
            ca, cb, cc, cd = st.columns([4, 1.5, 1, 0.5])
            desc  = ca.text_input("Penerangan", value=item["description"], key=f"desc_{i}", label_visibility="visible")
            price = cb.number_input("Harga (RM)", value=float(item["price"]), min_value=0.0, step=0.50, key=f"price_{i}")
            qty   = cc.number_input("Kuantiti", value=int(item["qty"]), min_value=1, step=1, key=f"qty_{i}")
            if cd.button("✕", key=f"del_{i}", help="Padam baris ini") and len(st.session_state.line_items) > 1:
                st.session_state.line_items.pop(i)
                st.rerun()
            st.session_state.line_items[i] = {"description": desc, "price": price, "qty": qty}
            st.markdown('</div>', unsafe_allow_html=True)

    if st.button("＋  Tambah Item", use_container_width=True):
        st.session_state.line_items.append({"description": "", "price": 0.0, "qty": 1})
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Notes
    st.markdown('<div class="section-header">Nota Kaki (Pilihan)</div>', unsafe_allow_html=True)
    footer_note = st.text_area(
        "Nota",
        value="Resit ini dijana secara digital dan sah tanpa tandatangan manual.",
        label_visibility="collapsed",
        height=70
    )

# ══════════════════════════════════════════════════════════════════════════════
# RIGHT — LIVE PREVIEW
# ══════════════════════════════════════════════════════════════════════════════

# Compute totals
total_qty   = sum(it["qty"] for it in st.session_state.line_items)
subtotal    = sum(it["price"] * it["qty"] for it in st.session_state.line_items)
grand_total = subtotal

status_html = (
    f'<span class="paid-badge">{status}</span>'
    if status == "PAID"
    else f'<span class="unpaid-badge">{status}</span>'
)

items_rows_html = ""
for it in st.session_state.line_items:
    sub = it["price"] * it["qty"]
    items_rows_html += f"""
    <tr>
      <td>{it['description']}</td>
      <td style="text-align:center">{it['price']:.2f}</td>
      <td style="text-align:center">{it['qty']}</td>
      <td style="text-align:right"><strong>{sub:.2f}</strong></td>
    </tr>"""

school_html = f'<div class="inv-school">{buyer_school}</div>' if buyer_school else ""
buyer_phone_html = f'<div class="inv-to-detail">{buyer_phone}</div>' if buyer_phone else ""
buyer_email_html = f'<div class="inv-to-detail">{buyer_email}</div>' if buyer_email else ""
seller_extra_html = f'<div>{seller_extra}</div>' if seller_extra else ""

contact_items = []
if seller_email: contact_items.append(f"E: {seller_email}")
if seller_phone: contact_items.append(f"T: {seller_phone}")
contact_row_html = "  &nbsp;|&nbsp;  ".join(contact_items)

with right:
    st.markdown('<div class="section-header">Pratonton Langsung</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="preview-box">
      <!-- Header Row -->
      <div class="inv-header">
        <div>
          <div class="inv-title">{doc_type.upper()}</div>
          <div class="inv-from">
            <strong>{seller_name}</strong>
            {seller_email}<br>
            {seller_phone}
            {seller_extra_html}
          </div>
        </div>
        <div>
          {status_html}
          <div class="inv-meta" style="margin-top:10px">
            No. Invois: <strong>{inv_number}</strong><br>
            Tarikh: <strong>{inv_date.strftime('%d-%m-%Y')}</strong>
          </div>
        </div>
      </div>

      <hr class="divider">

      <!-- To Section -->
      <div style="margin-bottom:20px">
        <div class="inv-to-label">Kepada:</div>
        <div class="inv-to-name">{buyer_name}</div>
        {school_html}
        {buyer_phone_html}
        {buyer_email_html}
      </div>

      <!-- Items Table -->
      <table class="item-table">
        <thead>
          <tr>
            <th>Butiran Produk</th>
            <th style="text-align:center">Harga (RM)</th>
            <th style="text-align:center">Kuantiti</th>
            <th style="text-align:right">Sub Jumlah (RM)</th>
          </tr>
        </thead>
        <tbody>
          {items_rows_html}
        </tbody>
      </table>

      <!-- Totals -->
      <div class="totals-section">
        <div class="totals-box">
          <div class="totals-row">
            <span>Jumlah Kuantiti</span><span>{total_qty}</span>
          </div>
          <div class="totals-row">
            <span>Sub Jumlah</span><span>RM {subtotal:.2f}</span>
          </div>
          <div class="totals-row grand">
            <span>Jumlah Keseluruhan</span><span>RM {grand_total:.2f}</span>
          </div>
        </div>
      </div>

      <!-- Footer -->
      <div class="inv-footer">
        {footer_note}
        <div class="contact-row">{contact_row_html}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ─── PDF Generation ──────────────────────────────────────────────────────
    def generate_pdf():
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(
            buffer, pagesize=A4,
            leftMargin=18*mm, rightMargin=18*mm,
            topMargin=16*mm, bottomMargin=16*mm
        )

        styles = getSampleStyleSheet()
        dark   = colors.HexColor("#1a1a2e")
        gold   = colors.HexColor("#f0c040")
        gray   = colors.HexColor("#6b6b80")
        light  = colors.HexColor("#f7f5f0")
        blue   = colors.HexColor("#3a7bd5")
        white  = colors.white

        def style(name, **kw):
            s = ParagraphStyle(name, **kw)
            return s

        title_s   = style("title",   fontSize=26, textColor=dark, leading=30, fontName="Helvetica-Bold")
        body_s    = style("body",    fontSize=9,  textColor=dark, leading=14, fontName="Helvetica")
        small_s   = style("small",   fontSize=8,  textColor=gray, leading=12, fontName="Helvetica")
        label_s   = style("label",   fontSize=7,  textColor=gray, leading=10, fontName="Helvetica", spaceAfter=2)
        name_s    = style("name",    fontSize=16, textColor=dark, leading=20, fontName="Helvetica-Bold")
        right_s   = style("right",   fontSize=9,  textColor=dark, leading=14, fontName="Helvetica", alignment=TA_RIGHT)
        center_s  = style("center",  fontSize=9,  textColor=dark, leading=14, fontName="Helvetica", alignment=TA_CENTER)
        footer_s  = style("footer",  fontSize=7.5,textColor=gray, leading=11, fontName="Helvetica", alignment=TA_CENTER)
        total_s   = style("total",   fontSize=16, textColor=dark, leading=20, fontName="Helvetica-Bold", alignment=TA_RIGHT)
        grand_s   = style("grand",   fontSize=8,  textColor=gray, leading=12, fontName="Helvetica", alignment=TA_RIGHT)

        story = []

        # ── Top header table ──────────────────────────────────────────────────
        status_color = dark if status == "PAID" else colors.HexColor("#856404")
        status_bg    = dark if status == "PAID" else colors.HexColor("#fff3cd")
        status_fg    = gold if status == "PAID" else colors.HexColor("#856404")

        status_cell = Paragraph(f'<b>{status}</b>', ParagraphStyle("st", fontSize=8, textColor=status_fg, fontName="Helvetica-Bold", alignment=TA_CENTER))
        inv_doc_title = Paragraph(doc_type.upper(), title_s)

        seller_para = Paragraph(
            f'<b>{seller_name}</b><br/>'
            f'<font color="#6b6b80">{seller_email}<br/>{seller_phone}'
            + (f'<br/>{seller_extra}' if seller_extra else '')
            + '</font>',
            body_s
        )
        inv_meta = Paragraph(
            f'<font color="#6b6b80">No. Invois: </font><b>{inv_number}</b><br/>'
            f'<font color="#6b6b80">Tarikh: </font><b>{inv_date.strftime("%d-%m-%Y")}</b>',
            right_s
        )

        header_data = [[inv_doc_title, ""], [seller_para, inv_meta]]
        header_table = Table(header_data, colWidths=[100*mm, 72*mm])
        header_table.setStyle(TableStyle([
            ("VALIGN",   (0,0), (-1,-1), "TOP"),
            ("ALIGN",    (1,0), (1,-1),  "RIGHT"),
            ("TOPPADDING",(0,0),(-1,-1), 0),
            ("BOTTOMPADDING",(0,0),(-1,-1), 0),
        ]))
        story.append(header_table)

        # Status badge row
        badge_data = [["", status_cell]]
        badge_table = Table(badge_data, colWidths=[100*mm, 72*mm])
        badge_table.setStyle(TableStyle([
            ("BACKGROUND",    (1,0),(1,0), status_bg),
            ("ROUNDEDCORNERS",(1,0),(1,0), [4,4,4,4]),
            ("TOPPADDING",    (1,0),(1,0), 5),
            ("BOTTOMPADDING", (1,0),(1,0), 5),
            ("LEFTPADDING",   (1,0),(1,0), 10),
            ("RIGHTPADDING",  (1,0),(1,0), 10),
            ("ALIGN",         (1,0),(1,0), "RIGHT"),
        ]))
        story.append(Spacer(1, 4*mm))
        story.append(badge_table)
        story.append(Spacer(1, 4*mm))
        story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e8e4dc")))
        story.append(Spacer(1, 5*mm))

        # ── Buyer section ─────────────────────────────────────────────────────
        story.append(Paragraph("KEPADA:", label_s))
        story.append(Paragraph(buyer_name, name_s))
        if buyer_school:
            story.append(Paragraph(buyer_school, ParagraphStyle("sch", fontSize=9, textColor=blue, leading=13, fontName="Helvetica-Oblique")))
        if buyer_phone:
            story.append(Paragraph(buyer_phone, small_s))
        if buyer_email:
            story.append(Paragraph(buyer_email, small_s))
        story.append(Spacer(1, 6*mm))

        # ── Items table ───────────────────────────────────────────────────────
        th_style = ParagraphStyle("th", fontSize=7.5, textColor=gray, fontName="Helvetica-Bold", spaceAfter=0)
        td_bold  = ParagraphStyle("tdb", fontSize=9,  textColor=dark, fontName="Helvetica-Bold")
        td_reg   = ParagraphStyle("tdr", fontSize=9,  textColor=dark, fontName="Helvetica")

        table_data = [[
            Paragraph("BUTIRAN PRODUK", th_style),
            Paragraph("HARGA (RM)", ParagraphStyle("thc", fontSize=7.5, textColor=gray, fontName="Helvetica-Bold", alignment=TA_CENTER)),
            Paragraph("KUANTITI",   ParagraphStyle("thc2", fontSize=7.5, textColor=gray, fontName="Helvetica-Bold", alignment=TA_CENTER)),
            Paragraph("SUB JUMLAH (RM)", ParagraphStyle("thr", fontSize=7.5, textColor=gray, fontName="Helvetica-Bold", alignment=TA_RIGHT)),
        ]]

        for it in st.session_state.line_items:
            sub = it["price"] * it["qty"]
            table_data.append([
                Paragraph(it["description"], td_bold),
                Paragraph(f'{it["price"]:.2f}', ParagraphStyle("num", fontSize=9, textColor=dark, fontName="Helvetica", alignment=TA_CENTER)),
                Paragraph(str(it["qty"]),       ParagraphStyle("num2", fontSize=9, textColor=dark, fontName="Helvetica", alignment=TA_CENTER)),
                Paragraph(f'<b>{sub:.2f}</b>',  ParagraphStyle("numr", fontSize=9, textColor=dark, fontName="Helvetica-Bold", alignment=TA_RIGHT)),
            ])

        items_table = Table(table_data, colWidths=[88*mm, 28*mm, 24*mm, 32*mm])
        items_table.setStyle(TableStyle([
            ("BACKGROUND",   (0,0),(-1,0), light),
            ("ROWBACKGROUNDS",(0,1),(-1,-1),[white, colors.HexColor("#faf9f6")]),
            ("TOPPADDING",   (0,0),(-1,-1), 8),
            ("BOTTOMPADDING",(0,0),(-1,-1), 8),
            ("LEFTPADDING",  (0,0),(-1,-1), 8),
            ("RIGHTPADDING", (0,0),(-1,-1), 8),
            ("LINEBELOW",    (0,0),(-1,-1), 0.5, colors.HexColor("#e8e4dc")),
            ("VALIGN",       (0,0),(-1,-1), "MIDDLE"),
        ]))
        story.append(items_table)
        story.append(Spacer(1, 4*mm))

        # ── Totals ────────────────────────────────────────────────────────────
        totals_data = [
            [Paragraph("Jumlah Kuantiti", grand_s), Paragraph(str(total_qty), grand_s)],
            [Paragraph("Sub Jumlah",      grand_s), Paragraph(f"RM {subtotal:.2f}", grand_s)],
            [Paragraph("<b>JUMLAH KESELURUHAN</b>",
                ParagraphStyle("grl", fontSize=14, textColor=dark, fontName="Helvetica-Bold", alignment=TA_RIGHT)),
             Paragraph(f"<b>RM {grand_total:.2f}</b>",
                ParagraphStyle("grr", fontSize=14, textColor=dark, fontName="Helvetica-Bold", alignment=TA_RIGHT))],
        ]
        totals_table = Table(totals_data, colWidths=[120*mm, 52*mm])
        totals_table.setStyle(TableStyle([
            ("ALIGN",       (0,0),(-1,-1), "RIGHT"),
            ("TOPPADDING",  (0,0),(-1,-1), 5),
            ("BOTTOMPADDING",(0,0),(-1,-1), 5),
            ("LINEBELOW",   (0,0),(1,1), 0.5, colors.HexColor("#e8e4dc")),
            ("BACKGROUND",  (0,2),(1,2), light),
            ("TOPPADDING",  (0,2),(1,2), 10),
            ("BOTTOMPADDING",(0,2),(1,2), 10),
            ("LEFTPADDING", (0,2),(1,2), 10),
            ("RIGHTPADDING",(0,2),(1,2), 10),
        ]))
        story.append(totals_table)
        story.append(Spacer(1, 8*mm))

        # ── Footer ────────────────────────────────────────────────────────────
        footer_data = [[
            Paragraph(footer_note, footer_s),
            Paragraph(contact_row_html.replace("|", "  |  "), ParagraphStyle(
                "fc", fontSize=8, textColor=gray, fontName="Helvetica", alignment=TA_CENTER
            ))
        ]]
        footer_table = Table([[Paragraph(
            footer_note + "<br/><br/>" + "  &nbsp;  ".join(contact_items),
            footer_s
        )]], colWidths=[172*mm])
        footer_table.setStyle(TableStyle([
            ("BACKGROUND",   (0,0),(-1,-1), light),
            ("ROUNDEDCORNERS",(0,0),(-1,-1),[6,6,6,6]),
            ("TOPPADDING",   (0,0),(-1,-1), 10),
            ("BOTTOMPADDING",(0,0),(-1,-1), 10),
            ("LEFTPADDING",  (0,0),(-1,-1), 12),
            ("RIGHTPADDING", (0,0),(-1,-1), 12),
            ("BOX",          (0,0),(-1,-1), 0.5, colors.HexColor("#d4cfc5"), 1, None, (3,3)),
        ]))
        story.append(footer_table)

        doc.build(story)
        buffer.seek(0)
        return buffer.read()

    pdf_bytes = generate_pdf()
    filename  = f"{doc_type.lower()}_{inv_number}_{inv_date.strftime('%Y%m%d')}.pdf"

    st.download_button(
        label=f"⬇  Muat Turun {doc_type} PDF",
        data=pdf_bytes,
        file_name=filename,
        mime="application/pdf",
        use_container_width=True,
    )

    st.markdown("""
    <div style="text-align:center; font-size:0.75rem; color:#aaa; margin-top:8px;">
    Fail PDF dijana secara automatik • Sah tanpa tandatangan manual
    </div>
    """, unsafe_allow_html=True)
