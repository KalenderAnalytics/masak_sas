"""
SibRaporu -> insan-okunur PDF, resmi formun (A–H) düzenini yansıtır.
AML uyum ekibinin arşiv/gözden geçirme için kullanacağı çıktı.
"""

from __future__ import annotations

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
)

from .models import SibRaporu
from .reference_tables import (
    HESAP_TURU_ADI, SUPHE_KATEGORI_ADI,
)

_styles = getSampleStyleSheet()
_h = ParagraphStyle("h", parent=_styles["Heading3"], spaceBefore=8, spaceAfter=3,
                    textColor=colors.HexColor("#1f3864"))
_n = ParagraphStyle("n", parent=_styles["Normal"], fontSize=8.5, leading=11)
_lbl = ParagraphStyle("lbl", parent=_n, textColor=colors.HexColor("#555"))


def _kv_table(rows):
    t = Table([[Paragraph(k, _lbl), Paragraph(str(v), _n)] for k, v in rows],
              colWidths=[45 * mm, 130 * mm], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("LINEBELOW", (0, 0), (-1, -1), 0.2, colors.HexColor("#e0e0e0")),
    ]))
    return t


def _grid_table(header, rows, widths):
    data = [header] + rows
    t = Table(data, colWidths=widths, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f3864")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTSIZE", (0, 0), (-1, -1), 7.5),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#f0f3f9")]),
    ]))
    return t


def build_pdf(rapor: SibRaporu, out_path: str) -> str:
    doc = SimpleDocTemplate(out_path, pagesize=A4,
                            topMargin=16 * mm, bottomMargin=16 * mm,
                            leftMargin=15 * mm, rightMargin=15 * mm)
    s = []

    s.append(Paragraph("ŞÜPHELİ İŞLEM BİLDİRİM FORMU", _styles["Title"]))
    s.append(Paragraph("MSK-FRM-ŞİB-001-2 &nbsp;|&nbsp; Bankalar için", _n))
    s.append(Spacer(1, 4))

    # A
    s.append(Paragraph("A — Formu Düzenleyen Banka", _h))
    s.append(_kv_table([
        ("Banka Unvanı", rapor.yukumlu.banka_unvani),
        ("EFT Kodu", rapor.yukumlu.eft_kodu),
    ]))

    # B
    b = rapor.bildirim
    s.append(Paragraph("B — Bildirime İlişkin Bilgiler", _h))
    b_rows = [
        ("Yükümlü Referans No", b.yukumlu_referans_no),
        ("Yeni / Ek", b.yeni_veya_ek.value),
        ("Bildirim Kategorisi", b.bildirim_kategorisi.value),
        ("Aciliyet", b.aciliyet.value),
        ("Bildirim Tarihi", rapor.bildirim_tarihi.strftime("%d.%m.%Y")),
    ]
    if b.onceki_referans_no:
        b_rows.insert(2, ("Önceki Referans No", b.onceki_referans_no))
    if b.teror_orgutu_turu:
        b_rows.insert(4, ("Terör Örgütü Türü", b.teror_orgutu_turu.value))
    s.append(_kv_table(b_rows))

    # C
    if rapor.gercek_kisiler:
        s.append(Paragraph("C — Gerçek Kişiler", _h))
        rows = []
        for k in rapor.gercek_kisiler:
            kimlik = k.tckn or k.yabanci_kimlik_no or k.vergi_kimlik_no or "-"
            rows.append([k.baglanti.value.replace("_", " ").title(),
                         k.gorunen_ad, kimlik, k.uyruk,
                         "Evet" if k.magdur_mu else "Hayır"])
        s.append(_grid_table(
            ["Bağlantı", "Ad Soyad", "Kimlik No", "Uyruk", "Mağdur"],
            rows, [42 * mm, 45 * mm, 35 * mm, 30 * mm, 18 * mm]))

    # D
    if rapor.tuzel_kisiler:
        s.append(Paragraph("D — Tüzel / Diğer Kişiler", _h))
        rows = []
        for t in rapor.tuzel_kisiler:
            rows.append([t.baglanti.value.replace("_", " ").title(),
                         t.unvan, t.vergi_kimlik_no or "-",
                         t.kuruldugu_ulke or "-"])
        s.append(_grid_table(
            ["Bağlantı", "Unvan", "Vergi No", "Ülke"],
            rows, [42 * mm, 70 * mm, 33 * mm, 25 * mm]))

    # E
    if rapor.supheli_islemler:
        s.append(Paragraph("E — Şüpheli İşlemler", _h))
        rows = []
        for i in rapor.supheli_islemler:
            tarih = i.baslangic_tarihi.strftime("%d.%m.%Y")
            if i.bitis_tarihi:
                tarih += " – " + i.bitis_tarihi.strftime("%d.%m.%Y")
            turler = ", ".join(t.value for t in i.islem_turleri)
            rows.append([tarih, i.cesit.value.replace("_", " ").title(),
                         f"{i.tutar:,.2f} {i.para_birimi}",
                         f"{i.tutar_tp:,.2f}", turler])
        rows.append(["", "", "", f"Σ {rapor.toplam_tutar_tp:,.2f}", ""])
        s.append(_grid_table(
            ["Tarih", "Çeşit", "Tutar", "Tutar (TP)", "İşlem Türleri"],
            rows, [42 * mm, 22 * mm, 35 * mm, 28 * mm, 48 * mm]))

    # F
    if rapor.hesaplar:
        s.append(Paragraph("F — Hesap Bilgileri", _h))
        rows = []
        for h in rapor.hesaplar:
            rows.append([HESAP_TURU_ADI.get(h.hesap_turu.value, h.hesap_turu.value),
                         h.iban or h.hesap_no or "-",
                         h.bulundugu_kurulus or "-",
                         "Var" if h.yasal_kisitlama_var else "Yok"])
        s.append(_grid_table(
            ["Hesap Türü", "IBAN / Hesap No", "Kuruluş", "Yasal Kısıt."],
            rows, [45 * mm, 55 * mm, 45 * mm, 22 * mm]))

    # G
    s.append(Paragraph("G — Şüphe Kategorileri", _h))
    for sk in rapor.suphe_kategorileri:
        s.append(Paragraph(
            f"• <b>{sk.value}</b> — {SUPHE_KATEGORI_ADI.get(sk.value, '')}", _n))

    # H
    s.append(Paragraph("H — Açıklama", _h))
    s.append(Paragraph(rapor.aciklama.replace("\n", "<br/>"), _n))

    # Şüpheli işlem tipleri (Tablo 12 referansı — form dışı, analist etiketi)
    if rapor.supheli_islem_tipleri:
        from .typologies import tip_aciklama
        s.append(Paragraph("Eşleşen Şüpheli İşlem Tipleri (Tablo 12)", _h))
        for kod in rapor.supheli_islem_tipleri:
            s.append(Paragraph(
                f"• <b>{kod}</b> — {tip_aciklama(kod) or ''}", _n))

    if rapor.vvi_case_url:
        s.append(Spacer(1, 6))
        s.append(Paragraph(
            f'<font size=7 color="grey">VVI Case: {rapor.vvi_case_url}</font>', _n))

    doc.build(s)
    return out_path
