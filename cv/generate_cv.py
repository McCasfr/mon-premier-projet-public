#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Générateur du CV de Sènami Corneille AÏZANNON au format PDF A4.

Mise en page « norme CV » : A4 portrait, marges équilibrées (17 mm),
une colonne latérale pour l'état civil / langues / compétences et une
colonne principale pour le parcours, police Lato intégrée au PDF (rendu
identique sur tout appareil), titres de section avec filet doré, liens
courriel cliquables, pied de page avec pagination « Page X / Y ».

Usage :
    python3 cv/generate_cv.py                 # → cv/CV_Aizannon_Senami_Corneille.pdf
    python3 cv/generate_cv.py -o autre.pdf    # chemin de sortie personnalisé
"""

from __future__ import annotations

import argparse
import io
import os
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    BaseDocTemplate, Frame, FrameBreak, Image, NextPageTemplate, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
FONTS = os.path.join(ASSETS, "fonts")

# --------------------------------------------------------------------------
# Palette et constantes de page
# --------------------------------------------------------------------------
NAVY = colors.HexColor("#16365c")
GOLD = colors.HexColor("#bf9000")
INK = colors.HexColor("#1a1a1a")
MUTED = colors.HexColor("#5a5a5a")
RULE = colors.HexColor("#cfd4da")
LIGHT = colors.HexColor("#f2f4f7")
GREY = colors.HexColor("#777777")

PAGE_W, PAGE_H = A4  # 210 × 297 mm
M_LEFT = 17 * mm
M_RIGHT = 17 * mm
M_TOP = 15 * mm
M_BOTTOM = 14 * mm
CONTENT_W = PAGE_W - M_LEFT - M_RIGHT

BAND_FIRST = 5.2 * mm      # bandeau bicolore, page 1
BAND_LATER = 3.0 * mm      # bandeau bicolore, pages suivantes
HEADER_H = 36.5 * mm       # zone en-tête (nom + photo), page 1
SIDE_W = 60 * mm           # colonne latérale
GUTTER = 7 * mm
MAIN_W = CONTENT_W - SIDE_W - GUTTER

FONT_DIR = {
    "Lato": "Lato-Regular.ttf",
    "Lato-Bold": "Lato-Bold.ttf",
    "Lato-Italic": "Lato-Italic.ttf",
    "Lato-BoldItalic": "Lato-BoldItalic.ttf",
    "Lato-Black": "Lato-Black.ttf",
}


def register_fonts() -> None:
    for name, filename in FONT_DIR.items():
        pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, filename)))
    pdfmetrics.registerFontFamily(
        "Lato",
        normal="Lato",
        bold="Lato-Bold",
        italic="Lato-Italic",
        boldItalic="Lato-BoldItalic",
    )


# --------------------------------------------------------------------------
# Styles de paragraphe
# --------------------------------------------------------------------------
def build_styles() -> dict[str, ParagraphStyle]:
    s: dict[str, ParagraphStyle] = {}

    # En-tête
    s["name"] = ParagraphStyle(
        "name", fontName="Lato-Black", fontSize=20, leading=23.5,
        textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.2 * mm,
    )
    s["qualif"] = ParagraphStyle(
        "qualif", fontName="Lato-Bold", fontSize=9.2, leading=12.2,
        textColor=GOLD, alignment=TA_LEFT, spaceAfter=2.2 * mm,
    )
    s["contact"] = ParagraphStyle(
        "contact", fontName="Lato", fontSize=8.2, leading=11.8,
        textColor=INK, alignment=TA_LEFT,
    )

    # Titres de section
    s["section"] = ParagraphStyle(
        "section", fontName="Lato-Bold", fontSize=10.0, leading=12.4,
        textColor=NAVY, alignment=TA_LEFT,
    )
    s["section_side"] = ParagraphStyle(
        "section_side", fontName="Lato-Bold", fontSize=9.0, leading=11.4,
        textColor=NAVY, alignment=TA_LEFT,
    )

    # Colonne principale
    s["body"] = ParagraphStyle(
        "body", fontName="Lato", fontSize=9.0, leading=12.1,
        textColor=INK, alignment=TA_LEFT, spaceAfter=1.1 * mm,
    )
    s["body_last"] = ParagraphStyle("body_last", parent=s["body"], spaceAfter=0)
    s["subhead"] = ParagraphStyle(
        "subhead", fontName="Lato-Bold", fontSize=8.2, leading=11,
        textColor=GOLD, alignment=TA_LEFT, spaceBefore=0.9 * mm,
        spaceAfter=0.6 * mm,
    )
    s["subhead_side"] = ParagraphStyle(
        "subhead_side", fontName="Lato-Bold", fontSize=7.4, leading=9.8,
        textColor=GOLD, alignment=TA_LEFT, spaceBefore=1.0 * mm,
        spaceAfter=0.7 * mm,
    )
    s["date"] = ParagraphStyle(
        "date", fontName="Lato-Bold", fontSize=8.3, leading=11.6,
        textColor=NAVY, alignment=TA_LEFT,
    )

    # Colonne latérale
    s["side_label"] = ParagraphStyle(
        "side_label", fontName="Lato-Bold", fontSize=6.3, leading=8.6,
        textColor=MUTED, alignment=TA_LEFT, spaceAfter=0.2 * mm,
    )
    s["side_value"] = ParagraphStyle(
        "side_value", fontName="Lato", fontSize=8.3, leading=11.0,
        textColor=INK, alignment=TA_LEFT,
    )
    s["side_item"] = ParagraphStyle(
        "side_item", fontName="Lato", fontSize=8.2, leading=11.0,
        textColor=INK, alignment=TA_LEFT, spaceAfter=1.1 * mm,
    )
    s["side_bullet"] = ParagraphStyle(
        "side_bullet", fontName="Lato", fontSize=8.2, leading=11.0,
        textColor=INK, alignment=TA_LEFT, spaceAfter=0.7 * mm,
        bulletFontName="Lato-Bold", bulletFontSize=8.2, bulletColor=GOLD,
        bulletIndent=0, leftIndent=3.4 * mm,
    )
    s["side_small"] = ParagraphStyle(
        "side_small", fontName="Lato-Italic", fontSize=7.4, leading=10,
        textColor=MUTED, alignment=TA_CENTER,
    )
    s["declare"] = ParagraphStyle(
        "declare", fontName="Lato-Italic", fontSize=7.6, leading=10.4,
        textColor=INK, alignment=TA_LEFT,
    )

    # Tableau diplômes
    s["th"] = ParagraphStyle(
        "th", fontName="Lato-Bold", fontSize=8.2, leading=10.5,
        textColor=colors.white, alignment=TA_LEFT,
    )
    s["td"] = ParagraphStyle(
        "td", fontName="Lato", fontSize=8.7, leading=11.5,
        textColor=INK, alignment=TA_LEFT,
    )
    s["td_c"] = ParagraphStyle(
        "td_c", parent=s["td"], alignment=TA_CENTER,
        fontName="Lato-Bold", textColor=NAVY,
    )
    return s


STYLES = build_styles()


# --------------------------------------------------------------------------
# Composants de mise en page
# --------------------------------------------------------------------------
def section_title(text: str, width: float, side: bool = False, space_before: float = 0) -> Table:
    """Titre de section en capitales, filet doré à gauche."""
    style = STYLES["section_side"] if side else STYLES["section"]
    p = Paragraph(escape(text).upper(), style)
    t = Table([[p]], colWidths=[width])
    t.setStyle(TableStyle([
        ("LINEBEFORE", (0, 0), (0, 0), 2.2 if not side else 1.9, GOLD),
        ("LEFTPADDING", (0, 0), (-1, -1), 2.4 * mm),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0.4 * mm + space_before),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6 * mm if not side else 1.5 * mm),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    return t


def bullet(text: str) -> Paragraph:
    return Paragraph(text, STYLES["side_bullet"], bulletText="•")


def date_line(dates: str, text: str, width: float, last: bool = False) -> Table:
    """Ligne « dates | descriptif » de la colonne principale."""
    w_date = 25 * mm
    p_date = Paragraph(dates, STYLES["date"])
    p_text = Paragraph(text, STYLES["body_last"])
    t = Table([[p_date, p_text]], colWidths=[w_date, width - w_date])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0 if last else 0.75 * mm),
    ]))
    return t


def side_field(label: str, value: str) -> Table:
    """Bloc libellé / valeur de la colonne latérale, filet sous le libellé."""
    p_label = Paragraph(escape(label).upper(), STYLES["side_label"])
    p_value = Paragraph(value, STYLES["side_value"])
    t = Table([[p_label], [p_value]], colWidths=[SIDE_W])
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0.8 * mm),
        ("BOTTOMPADDING", (0, 1), (0, 1), 0),
        ("LINEBELOW", (0, 0), (0, 0), 0.35, RULE),
    ]))
    return t


# --------------------------------------------------------------------------
# Habillage des pages
# --------------------------------------------------------------------------
def _draw_band(c: pdfcanvas.Canvas, height: float) -> None:
    c.setFillColor(NAVY)
    c.rect(0, PAGE_H - height, PAGE_W * 0.76, height, stroke=0, fill=1)
    c.setFillColor(GOLD)
    c.rect(PAGE_W * 0.76, PAGE_H - height, PAGE_W * 0.24, height, stroke=0, fill=1)


def _draw_footer(c: pdfcanvas.Canvas, total: int | None) -> None:
    c.setStrokeColor(colors.HexColor("#d9d9d9"))
    c.setLineWidth(0.4)
    c.line(M_LEFT, 11.2 * mm, PAGE_W - M_RIGHT, 11.2 * mm)
    c.setFont("Lato", 7.4)
    c.setFillColor(GREY)
    c.drawString(M_LEFT, 7.6 * mm, "Sènami Corneille AÏZANNON — Curriculum Vitae")
    if total and total > 1:
        c.drawRightString(PAGE_W - M_RIGHT, 7.6 * mm, f"Page {c.getPageNumber()} / {total}")


def make_on_page(kind: str, total: int | None):
    def on_page(c: pdfcanvas.Canvas, doc) -> None:
        c.saveState()
        _draw_band(c, BAND_FIRST if kind == "first" else BAND_LATER)
        _draw_footer(c, total)
        c.restoreState()
    return on_page


# --------------------------------------------------------------------------
# Contenu : en-tête
# --------------------------------------------------------------------------
def header_flowables() -> list:
    photo_w, photo_h = 25.5 * mm, 32.5 * mm
    photo = Image(os.path.join(ASSETS, "photo.jpg"), width=photo_w, height=photo_h)
    photo_box = Table([[photo]], colWidths=[photo_w + 3.4 * mm], rowHeights=[photo_h + 2.6 * mm])
    photo_box.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("BOX", (0, 0), (-1, -1), 0.6, NAVY),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))

    name = Paragraph("Sènami Corneille AÏZANNON", STYLES["name"])
    qualif = Paragraph(
        "Instituteur de l’enseignement primaire — Chef de division chargé de "
        "l’organisation scolaire, de la prévision et de l’informatique",
        STYLES["qualif"],
    )
    contacts = Paragraph(
        'Tél. : 01 95 23 61 08 · 01 47 43 49 30 · 01 96 03 20 76<br/>'
        'Courriel : <link href="mailto:scaizannon@gouv.bj" color="#16365c">scaizannon@gouv.bj</link> · '
        '<link href="mailto:mccasfr@proton.me" color="#16365c">mccasfr@proton.me</link> · '
        '<link href="mailto:mccasfr@gmail.com" color="#16365c">mccasfr@gmail.com</link><br/>'
        'Matricule 29737 — Grade B1-6',
        STYLES["contact"],
    )

    box_w = photo_w + 3.4 * mm
    w_left = CONTENT_W - box_w - 4 * mm
    t = Table([[ [name, qualif, contacts], photo_box ]], colWidths=[w_left, box_w])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (0, 0), "MIDDLE"),
        ("VALIGN", (1, 0), (1, 0), "MIDDLE"),
        ("ALIGN", (1, 0), (1, 0), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ]))
    return [t]


# --------------------------------------------------------------------------
# Contenu : colonne latérale (page 1)
# --------------------------------------------------------------------------
def side_column() -> list:
    side: list = []

    # --- ÉTAT CIVIL ---
    side.append(section_title("État civil", SIDE_W, side=True))
    civil = [
        ("Nom", "AÏZANNON"),
        ("Prénoms", "Sènami Corneille"),
        ("Date et lieu de naissance", "23 mai 1983 à Cana"),
        ("Situation matrimoniale", "Célibataire, avec enfants"),
        ("Nationalité", "Béninoise"),
        ("Profession", "Instituteur"),
        ("Matricule", "29737"),
        ("Grade", "B1-6"),
    ]
    blocks = [side_field(lbl, val) for lbl, val in civil]
    for i, b in enumerate(blocks):
        side.append(b)
        if i != len(blocks) - 1:
            side.append(Spacer(1, 0.7 * mm))
    side.append(Spacer(1, 3.2 * mm))

    # --- LANGUES ---
    side.append(section_title("Langues", SIDE_W, side=True))
    side.append(Paragraph(
        "<b>Fongbé · Goun · Dendi</b><br/>Français · Anglais (bribes)",
        STYLES["side_item"],
    ))
    side.append(Spacer(1, 2.8 * mm))

    # --- DISTINCTIONS ---
    side.append(section_title("Distinctions", SIDE_W, side=True))
    side.append(Paragraph(
        "<b>2025</b> — Félicitations et encouragement de la CS Parakou 2.",
        STYLES["side_item"],
    ))
    side.append(Paragraph(
        "<b>2011</b> — Félicitations et encouragement de la Mairie de Malanville.",
        STYLES["side_item"],
    ))
    side.append(Spacer(1, 2.8 * mm))

    # --- COMPÉTENCES ---
    side.append(section_title("Compétences", SIDE_W, side=True))
    side.append(Paragraph("Informatique", STYLES["subhead_side"]))
    for txt in [
        "Suite bureautique Microsoft : Word, Excel, PowerPoint, etc.",
        "Navigation et outils en ligne : Skype, Gmail, Zoom, Google, Yahoo…",
        "Outils de bureau : imprimantes, copieurs, scanners, projecteurs.",
        "Maintenance informatique et utilisation de l’IA.",
    ]:
        side.append(bullet(txt))
    side.append(Paragraph("Autres compétences", STYLES["subhead_side"]))
    side.append(bullet(
        "Outils de communication en ligne et réseaux sociaux : Meta (Facebook), "
        "X, TikTok, Instagram, Niki Live, Poppo Live, etc."
    ))
    side.append(Spacer(1, 2.8 * mm))

    # --- ATTESTATION ET SIGNATURE ---
    side.append(section_title("Attestation", SIDE_W, side=True))
    side.append(Paragraph(
        "Je certifie exacts sur foi et honneur les renseignements ci-dessus "
        "fournis par moi-même.",
        STYLES["declare"],
    ))
    side.append(Spacer(1, 2.2 * mm))
    sig_path = os.path.join(ASSETS, "signature.png")
    sig_w = 40 * mm
    sig = Image(sig_path, width=sig_w, height=sig_w * 158 / 399)
    sig.hAlign = "CENTER"
    side.append(sig)
    side.append(Spacer(1, 1.0 * mm))
    side.append(Paragraph("Le titulaire", STYLES["side_small"]))
    return side


# --------------------------------------------------------------------------
# Contenu : colonne principale
# --------------------------------------------------------------------------
def main_column() -> list:
    main: list = []
    W = MAIN_W

    # --- ÉTUDES ACADÉMIQUES ---
    main.append(section_title("Études académiques", W))
    main.append(Paragraph(
        "<b>Enseignement primaire</b> — 1989-1990 : EPP Cana-Kpahé (Zogbodomè) · "
        "1991-1992 : CSP St-Raymond (Cotonou) · 1993-1994 : EPP Hindé/D (Cotonou) · "
        "1995-1996 : EPP Cana-Kpahé (Zogbodomè).",
        STYLES["body"],
    ))
    main.append(Paragraph(
        "<b>Enseignement secondaire</b> — 1996-2002 : CEG Hubert Maga (Parakou).",
        STYLES["body_last"],
    ))
    main.append(Spacer(1, 2.0 * mm))

    # --- DIPLÔMES OBTENUS ---
    main.append(section_title("Diplômes obtenus", W))
    dipl_data = [
        [Paragraph("ANNÉE", STYLES["th"]), Paragraph("DIPLÔME", STYLES["th"]),
         Paragraph("ÉTABLISSEMENT", STYLES["th"])],
        [Paragraph("1995", STYLES["td_c"]), Paragraph("CEP", STYLES["td"]),
         Paragraph("EPP Cana-Kpahé", STYLES["td"])],
        [Paragraph("2000", STYLES["td_c"]), Paragraph("BEPC", STYLES["td"]),
         Paragraph("CEG Hubert Maga (Parakou)", STYLES["td"])],
        [Paragraph("2011", STYLES["td_c"]), Paragraph("CEAP/EP", STYLES["td"]),
         Paragraph("CS Gogounou", STYLES["td"])],
        [Paragraph("2015", STYLES["td_c"]), Paragraph("CAP/EP", STYLES["td"]),
         Paragraph("CS Tchaourou", STYLES["td"])],
    ]
    dipl = Table(dipl_data, colWidths=[18 * mm, 30 * mm, W - 48 * mm])
    dipl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 1.1 * mm),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 1.1 * mm),
        ("LEFTPADDING", (0, 0), (-1, -1), 2.2 * mm),
        ("RIGHTPADDING", (0, 0), (-1, -1), 2.2 * mm),
        ("LINEBELOW", (0, 1), (-1, -1), 0.3, RULE),
        ("BOX", (0, 0), (-1, -1), 0.5, RULE),
    ]))
    main.append(dipl)
    main.append(Spacer(1, 2.0 * mm))

    # --- FORMATIONS ---
    main.append(section_title("Formations", W))
    formations = [
        ("2026", "Formation en suivi-évaluation."),
        ("2024", "Formation en gestion administrative et financière."),
        ("2023", "Formation ICDL Africa — Profil Certificate Spreadsheets, MS Office 2016/6.0."),
        ("2021", "Formation SANKORE sur la conception d’outils pédagogiques numériques."),
        ("2008", "Formation en informatique et opérateur de saisie (Word, Excel, PowerPoint, Internet, etc.)."),
        ("2007", "Stage de formation des jeunes à l’entrepreneuriat — Ministère de la Jeunesse, des Sports et des Loisirs."),
        ("2004", "Stage d’initiation aux techniques de journalisme et du reportage radiophonique — Radio Arzèkè FM, Parakou."),
        ("2003", "Brevet national de secouriste — premiers secours à base communautaire, Croix-Rouge béninoise."),
    ]
    for i, (year, desc) in enumerate(formations):
        main.append(date_line(year, desc, W, last=(i == len(formations) - 1)))
    main.append(Spacer(1, 2.0 * mm))

    # --- EXPÉRIENCES PROFESSIONNELLES ---
    main.append(section_title("Expériences professionnelles", W))

    main.append(Paragraph("Secteur privé", STYLES["subhead"]))
    main.append(date_line("2005 – 2007", "Instituteur au CSP Guidibi & Fils (Parakou).", W))

    main.append(Paragraph("Enseignement public — communautaire", STYLES["subhead"]))
    main.append(date_line("2003 – 2004", "Instituteur à l’EPP Sori/A (CS Gogounou).", W))
    main.append(date_line("2004 – 2005", "Instituteur à l’EPP Banikanni 1/D (CS Parakou).", W))

    main.append(Paragraph("Enseignement public — agent de l’État", STYLES["subhead"]))
    public = [
        ("2007 – 2008", "Instituteur à l’EPP Bangou (CS Malanville)."),
        ("2008 – 2011", "Instituteur à l’EPP Garou/A (CS Malanville)."),
        ("2011 – 2014", "Instituteur à l’EPP Gourou Bansou/A (CS Gogounou)."),
        ("2014 – 2022", "Instituteur à l’EPP Bouyagui N’Kparou (CS Tchaourou)."),
        ("2022 – 2025", "Instituteur à l’EPP Albarika/C."),
        ("2025 – à ce jour", "Instituteur à l’EPP N’kwéi-Buya."),
    ]
    for i, (dates, desc) in enumerate(public):
        main.append(date_line(dates, desc, W, last=(i == len(public) - 1)))

    main.append(Paragraph("Autres fonctions", STYLES["subhead"]))
    main.append(Paragraph(
        "<b>Depuis 2019</b> — Collaborateur personnel de soutien ; Chef de division chargé de "
        "l’organisation scolaire, de la prévision et de l’informatique à la Circonscription "
        "scolaire de Parakou 1 (ex-Parakou 2).",
        STYLES["body_last"],
    ))
    return main


# --------------------------------------------------------------------------
# Construction du document (deux passes : comptage puis pagination)
# --------------------------------------------------------------------------
class CVDocTemplate(BaseDocTemplate):
    """Document PDF avec langue française déclarée dans le catalogue."""

    def beforeDocument(self) -> None:
        super().beforeDocument()
        try:
            self.canv._doc.Catalog.Lang = "fr-FR"
        except Exception:
            pass


def _make_doc(target, total: int | None) -> BaseDocTemplate:
    doc = CVDocTemplate(
        target,
        pagesize=A4,
        leftMargin=M_LEFT,
        rightMargin=M_RIGHT,
        topMargin=M_TOP,
        bottomMargin=M_BOTTOM,
        title="Curriculum Vitae — Sènami Corneille AÏZANNON",
        author="Sènami Corneille AÏZANNON",
        subject="Curriculum vitae",
        creator="CV generator (ReportLab)",
        keywords="CV, curriculum vitae, instituteur, Bénin",
    )

    # Page 1 : en-tête pleine largeur + deux colonnes
    header_h = HEADER_H
    frame_header = Frame(
        M_LEFT, PAGE_H - M_TOP - header_h, CONTENT_W, header_h,
        id="header", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
    )
    body_top = PAGE_H - M_TOP - header_h - 2.0 * mm
    frame_side = Frame(
        M_LEFT, M_BOTTOM, SIDE_W, body_top - M_BOTTOM,
        id="side", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
    )
    frame_main = Frame(
        M_LEFT + SIDE_W + GUTTER, M_BOTTOM, MAIN_W, body_top - M_BOTTOM,
        id="main", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0,
    )

    # Pages suivantes : pleine largeur, sous le bandeau
    frame_full = Frame(
        M_LEFT, M_BOTTOM, CONTENT_W, PAGE_H - BAND_LATER - 9 * mm - M_BOTTOM,
        id="full", leftPadding=0, rightPadding=0, topPadding=3 * mm, bottomPadding=0,
    )

    doc.addPageTemplates([
        PageTemplate(id="first", frames=[frame_header, frame_side, frame_main],
                     onPage=make_on_page("first", total)),
        PageTemplate(id="later", frames=[frame_full],
                     onPage=make_on_page("later", total)),
    ])
    return doc


def _build_story() -> list:
    """Story neuve à chaque passe (les flowables ReportLab sont à usage unique)."""
    return (
        [NextPageTemplate("later")]
        + header_flowables()
        + [FrameBreak()]
        + side_column()
        + [FrameBreak()]
        + main_column()
    )


def build(output_path: str) -> str:
    register_fonts()

    # Passe 1 : compter les pages (sortie jetable)
    probe = _make_doc(io.BytesIO(), total=None)
    probe.build(_build_story())
    total = probe.page

    # Passe 2 : document final avec « Page X / Y »
    doc = _make_doc(output_path, total=total)
    doc.build(_build_story())
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Génère le CV au format PDF A4.")
    default_out = os.path.join(HERE, "CV_Aizannon_Senami_Corneille.pdf")
    parser.add_argument("-o", "--output", default=default_out, help="chemin du PDF généré")
    args = parser.parse_args()
    out = build(args.output)
    print(f"PDF généré : {out}")


if __name__ == "__main__":
    main()
