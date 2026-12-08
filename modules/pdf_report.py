
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)


def generate_pdf_report(
    percentage,
    nlp_percentage,
    ai_percentage,
    matched_skills,
    missing_skills,
    suggestions
):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#12345a"),
        fontSize=22,
        spaceAfter=20
    )

    section_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#2563eb"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    content = []

    # Report title
    content.append(
        Paragraph("AI Resume Analysis Report", title_style)
    )

    # Job Match Percentage
    content.append(
        Paragraph(
            f"Job Match Percentage: {percentage}%",
            section_style
        )
    )

    # TF-IDF Similarity
    content.append(
        Paragraph(
            f"TF-IDF Text Similarity: {nlp_percentage}%",
            section_style
        )
    )

    # AI Semantic Similarity
    content.append(
        Paragraph(
            f"AI Semantic Similarity: {ai_percentage}%",
            section_style
        )
    )

    content.append(Spacer(1, 0.2 * inch))

    # Matched skills
    content.append(
        Paragraph("Matched Skills", section_style)
    )

    if matched_skills:
        for skill in matched_skills:
            content.append(
                Paragraph(
                    "&#8226; " + escape(str(skill)),
                    normal_style
                )
            )
    else:
        content.append(
            Paragraph("No matching skills found.", normal_style)
        )

    # Missing skills
    content.append(
        Paragraph("Missing Skills", section_style)
    )

    if missing_skills:
        for skill in missing_skills:
            content.append(
                Paragraph(
                    "&#8226; " + escape(str(skill)),
                    normal_style
                )
            )
    else:
        content.append(
            Paragraph("No missing skills detected.", normal_style)
        )

    # Recommendations
    content.append(
        Paragraph("Resume Improvement Suggestions", section_style)
    )

    if suggestions:
        for suggestion in suggestions:
            content.append(
                Paragraph(
                    "&#8226; " + escape(str(suggestion)),
                    normal_style
                )
            )
    else:
        content.append(
            Paragraph("No recommendations available.", normal_style)
        )

    # Build PDF
    pdf.build(content)

    buffer.seek(0)

    return buffer.getvalue()
