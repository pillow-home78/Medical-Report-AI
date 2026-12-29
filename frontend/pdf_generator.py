
from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    KeepTogether
)


# ==========================================
# HELPER FUNCTION
# ==========================================

def safe_text(value):
    """Safely escape special HTML characters for ReportLab."""
    return escape(str(value))


# ==========================================
# MAIN PDF GENERATOR
# ==========================================

def generate_pdf_report(parameters, health_insights=None, health_summary=None):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=22,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#174A7E"),
        spaceAfter=8
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#174A7E"),
        spaceBefore=12,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        "CustomNormal",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13
    )

    story = []

    # ==========================================
    # 1. REPORT HEADER
    # ==========================================

    story.append(
        Paragraph("MEDICAL REPORT AI", title_style)
    )

    story.append(
        Paragraph(
            "Medical Report Analysis",
            ParagraphStyle(
                "Subtitle",
                parent=normal_style,
                alignment=TA_CENTER,
                fontSize=11
            )
        )
    )

    story.append(Spacer(1, 10))

    generated_date = datetime.now().strftime("%d-%m-%Y %H:%M")

    story.append(
        Paragraph(
            f"<b>Report Generated:</b> {generated_date}",
            normal_style
        )
    )

    story.append(Spacer(1, 15))

    # ==========================================
    # 2. PARAMETER ANALYSIS
    # ==========================================

    story.append(
        Paragraph("1. Medical Parameter Analysis", heading_style)
    )

    table_data = [
        [
            "Parameter",
            "Value",
            "Unit",
            "Reference Range",
            "Status"
        ]
    ]

    for item in parameters:

        parameter = safe_text(item.get("parameter", "N/A"))
        value = safe_text(item.get("value") or "N/A")
        unit = safe_text(item.get("unit") or "N/A")

        reference = safe_text(
            item.get("reference_range")
            or item.get("reference")
            or "N/A"
        )

        status = safe_text(
            item.get("status", "UNKNOWN").upper()
        )

        table_data.append([
            Paragraph(parameter, normal_style),
            Paragraph(value, normal_style),
            Paragraph(unit, normal_style),
            Paragraph(reference, normal_style),
            Paragraph(status, normal_style)
        ])

    parameter_table = Table(
        table_data,
        colWidths=[
            43 * mm,
            22 * mm,
            23 * mm,
            52 * mm,
            22 * mm
        ],
        repeatRows=1
    )

    parameter_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#174A7E")),

            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

            ("LEFTPADDING", (0, 0), (-1, -1), 5),

            ("RIGHTPADDING", (0, 0), (-1, -1), 5),

            ("TOPPADDING", (0, 0), (-1, -1), 7),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ])
    )

    # Status-wise background colours

    for row_index, item in enumerate(parameters, start=1):

        status = str(
            item.get("status", "UNKNOWN")
        ).upper()

        if status == "NORMAL":
            bg = colors.HexColor("#DFF2E1")

        elif status == "LOW":
            bg = colors.HexColor("#FFF0CC")

        elif status == "HIGH":
            bg = colors.HexColor("#FADBD8")

        else:
            bg = colors.HexColor("#EAECEE")

        parameter_table.setStyle(
            TableStyle([
                ("BACKGROUND", (4, row_index), (4, row_index), bg)
            ])
        )

    story.append(parameter_table)

    story.append(Spacer(1, 15))

    # ==========================================
    # 3. HEALTH SUMMARY
    # ==========================================

    story.append(
        Paragraph("2. Health Summary", heading_style)
    )

    if isinstance(health_summary, dict):

        for key, value in health_summary.items():

            formatted_key = safe_text(
                key.replace("_", " ").title()
            )

            if isinstance(value, list):

                formatted_value = (
                    ", ".join(str(item) for item in value)
                    if value else "None"
                )

            else:

                formatted_value = str(value)

            formatted_value = safe_text(formatted_value)

            story.append(
                Paragraph(
                    f"<b>{formatted_key}:</b> {formatted_value}",
                    normal_style
                )
            )

            story.append(Spacer(1, 4))

    elif health_summary:

        story.append(
            Paragraph(
                safe_text(health_summary),
                normal_style
            )
        )

    else:

        story.append(
            Paragraph(
                "Health summary is not available.",
                normal_style
            )
        )

    story.append(Spacer(1, 15))

    # ==========================================
    # 4. SMART HEALTH INSIGHTS
    # ==========================================

    story.append(
        Paragraph("3. Smart Health Insights", heading_style)
    )

    if health_insights:

        for insight in health_insights:

            parameter = safe_text(
                insight.get("parameter", "Unknown")
            )

            status = safe_text(
                insight.get("status", "UNKNOWN")
            )

            message = safe_text(
                insight.get("message", "")
            )

            suggestions = insight.get("suggestions", [])

            insight_content = [

                Paragraph(
                    f"<b>{parameter} - {status}</b>",
                    normal_style
                ),

                Spacer(1, 4),

                Paragraph(message, normal_style),

                Spacer(1, 4),

                Paragraph("<b>Suggestions:</b>", normal_style)
            ]

            for suggestion in suggestions:

                insight_content.append(
                    Paragraph(
                        f"&bull; {safe_text(suggestion)}",
                        normal_style
                    )
                )

            insight_content.append(Spacer(1, 10))

            story.append(
                KeepTogether(insight_content)
            )

    else:

        story.append(
            Paragraph(
                "No health insights are available.",
                normal_style
            )
        )

    story.append(Spacer(1, 15))

    # ==========================================
    # 5. MEDICAL DISCLAIMER
    # ==========================================

    story.append(
        Paragraph("4. Medical Disclaimer", heading_style)
    )

    disclaimer = (
        "This report is generated for educational and informational "
        "purposes only. It is not a medical diagnosis or treatment advice. "
        "Laboratory results should be interpreted by a qualified "
        "healthcare professional along with symptoms and medical history."
    )

    story.append(
        Paragraph(disclaimer, normal_style)
    )

    # ==========================================
    # 6. GENERATE PDF
    # ==========================================

    doc.build(story)

    buffer.seek(0)

    return buffer
