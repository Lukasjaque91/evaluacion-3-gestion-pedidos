"""Append or replace the team's contribution update in the report PDF."""

from io import BytesIO
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Image as RLImage, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
PDF_PATH = ROOT / "01 Informe" / "Informe Evaluacion 3.pdf"
TMP_DIR = ROOT / "tmp"
ADDENDUM_PATH = TMP_DIR / "actualizacion-aportes.pdf"
MERGED_PATH = TMP_DIR / "informe-evaluacion-3-actualizado.pdf"
ADDENDUM_TITLE = "Actualización de aportes del equipo"


def build_addendum() -> bytes:
    output = BytesIO()
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="TitleGreen", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=20, leading=25, textColor=colors.HexColor("#155B43"), spaceAfter=5,
    ))
    styles.add(ParagraphStyle(
        name="Sub", parent=styles["Normal"], fontName="Helvetica", fontSize=10,
        leading=14, textColor=colors.HexColor("#63746C"), spaceAfter=14,
    ))
    styles.add(ParagraphStyle(
        name="BodyCustom", parent=styles["BodyText"], fontName="Helvetica",
        fontSize=10, leading=15, textColor=colors.HexColor("#18332A"), spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="Cell", parent=styles["BodyText"], fontName="Helvetica", fontSize=9,
        leading=12, textColor=colors.HexColor("#18332A"),
    ))
    styles.add(ParagraphStyle(
        name="CellHeader", parent=styles["BodyText"], fontName="Helvetica-Bold",
        fontSize=9, leading=12, textColor=colors.white,
    ))

    doc = SimpleDocTemplate(
        output, pagesize=A4, rightMargin=20 * mm, leftMargin=20 * mm,
        topMargin=24 * mm, bottomMargin=20 * mm,
        title="Actualización de aportes del equipo - Evaluación 3",
    )
    story = [
        Paragraph(ADDENDUM_TITLE, styles["TitleGreen"]),
        Paragraph("Evaluación 3 - Informe de implementación | 6 de diciembre de 2026", styles["Sub"]),
        Paragraph(
            "Esta hoja complementa el informe base y actualiza las menciones anteriores sobre los aportes del equipo. Los datos siguientes fueron informados por el equipo:",
            styles["BodyCustom"],
        ),
    ]
    rows = [
        [Paragraph("Integrante", styles["CellHeader"]), Paragraph("Aporte informado", styles["CellHeader"]), Paragraph("Estado", styles["CellHeader"])],
        [Paragraph("Lukas Jaque", styles["Cell"]), Paragraph("Realizó el prototipo y gestionó el repositorio de GitHub.", styles["Cell"]), Paragraph("Informado por el equipo", styles["Cell"])],
        [Paragraph("Jose Orellana", styles["Cell"]), Paragraph("Elaboró los informes del proyecto.", styles["Cell"]), Paragraph("Informado por el equipo", styles["Cell"])],
        [Paragraph("Matias Caceres", styles["Cell"]), Paragraph("Elaboró los informes del proyecto.", styles["Cell"]), Paragraph("Informado por el equipo", styles["Cell"])],
        [Paragraph("Fernando Fuentes", styles["Cell"]), Paragraph("No participó en el desarrollo del proyecto.", styles["Cell"]), Paragraph("Informado por el equipo", styles["Cell"])],
    ]
    table = Table(rows, colWidths=[42 * mm, 83 * mm, 42 * mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#155B43")),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#D5DED9")),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#D5DED9")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F8F6")]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.extend([
        table,
        Spacer(1, 14),
        Paragraph("La URL del repositorio sigue pendiente de comunicar al docente. Esta actualización no cambia los otros puntos pendientes de la entrega.", styles["BodyCustom"]),
        PageBreak(),
        Paragraph("Evidencia de ejecución móvil y teclado", styles["TitleGreen"]),
        Paragraph("Recorrido automatizado en Chrome local | 6 de diciembre de 2026", styles["Sub"]),
        Paragraph("Esta actualización reemplaza las filas del informe base que dejaban pendientes las capturas reales y la revisión de teclado; ambas se completaron.", styles["BodyCustom"]),
        Paragraph("Se comprobó el ingreso de pedido, la búsqueda de productos, el cálculo del total y el procesamiento administrativo. El pedido de prueba fue de 2 × Tallarines 400 g, total $2.580; al aprobarlo para Producción, el stock bajó de 150 a 148.", styles["BodyCustom"]),
        Paragraph("Las pantallas clave no presentaron desbordamiento horizontal en anchos de 320, 360, 375, 390, 414, 430, 768, 1024 y 1366 px. Con teclado se verificaron el foco visible, el inicio de sesión con Enter, la navegación por el menú, la adición y eliminación de una fila y el cierre del diálogo con Escape.", styles["BodyCustom"]),
    ])
    desktop = ROOT / "test-results" / "captura-app-pedido-escritorio-vista.png"
    mobile = ROOT / "test-results" / "captura-app-pedido-movil-vista.png"
    if desktop.exists() and mobile.exists():
        desktop_image = RLImage(str(desktop), width=120 * mm, height=79.1 * mm)
        mobile_image = RLImage(str(mobile), width=46 * mm, height=99.6 * mm)
        evidence = Table([[desktop_image, mobile_image]], colWidths=[120 * mm, 50 * mm], hAlign="LEFT")
        evidence.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ]))
        story.extend([
            evidence,
            Spacer(1, 6),
            Paragraph("Izquierda: escritorio 1366 × 900. Derecha: móvil 390 × 844. Capturas de la aplicación real.", styles["Sub"]),
        ])
    story.append(Paragraph("La navegación por teclado y el recorrido funcional se ejecutaron mediante automatización. No se realizó una prueba con una persona representativa; esa validación sigue pendiente y no se atribuye a los escenarios sintéticos.", styles["BodyCustom"]))
    doc.build(story)
    return output.getvalue()


def main() -> None:
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    ADDENDUM_PATH.write_bytes(build_addendum())
    reader = PdfReader(str(PDF_PATH))
    base_pages = list(reader.pages)
    markers = (ADDENDUM_TITLE, "Evidencia de ejecución móvil y teclado")
    addendum_start = next((i for i, page in enumerate(base_pages) if any(marker in (page.extract_text() or "") for marker in markers)), None)
    if addendum_start is not None:
        base_pages = base_pages[:addendum_start]

    writer = PdfWriter()
    for page in base_pages:
        writer.add_page(page)
    for page in PdfReader(str(ADDENDUM_PATH)).pages:
        writer.add_page(page)
    writer.add_metadata(reader.metadata or {})
    with MERGED_PATH.open("wb") as stream:
        writer.write(stream)
    MERGED_PATH.replace(PDF_PATH)
    print(f"Updated {PDF_PATH} with {len(PdfReader(str(PDF_PATH)).pages)} pages")


if __name__ == "__main__":
    main()
