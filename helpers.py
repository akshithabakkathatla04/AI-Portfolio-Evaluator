
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf_report(
    name,
    filename,
    skills,
    project_result,
    scores,
    job_results,
    evaluation
):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph("AI Portfolio Evaluation Report", styles["Title"])
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(f"<b>Candidate Name:</b> {name}", styles["Normal"])
    )

    content.append(
        Paragraph(f"<b>Resume:</b> {filename}", styles["Normal"])
    )

    content.append(Spacer(1, 15))

    # Technical Skills
    content.append(
        Paragraph("Technical Skills", styles["Heading2"])
    )

    for category, items in skills.items():

        content.append(
            Paragraph(
                f"<b>{category}:</b> {', '.join(items)}",
                styles["Normal"]
            )
        )

    content.append(Spacer(1, 15))

    # Project Analysis
    content.append(
        Paragraph("Project Analysis", styles["Heading2"])
    )

    content.append(
        Paragraph(
            f"Project Level: {project_result['Project Level']}",
            styles["Normal"]
        )
    )

    content.append(Spacer(1, 15))

    # Portfolio Scores
    content.append(
        Paragraph("Portfolio Scores", styles["Heading2"])
    )

    score_data = [["Category", "Marks"]]

    for category, score in scores.items():
        score_data.append([category, str(score)])

    table = Table(score_data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    content.append(table)

    content.append(Spacer(1, 15))

    # Job Recommendations
    content.append(
        Paragraph("Job Recommendations", styles["Heading2"])
    )

    for job in job_results:

        content.append(
            Paragraph(
                f"{job['Job Role']} - "
                f"{job['Match Percentage']}% match",
                styles["Normal"]
            )
        )

    # AI Evaluation
    content.append(
        Paragraph("AI Evaluation", styles["Heading2"])
    )

    for heading, items in evaluation.items():

        content.append(
            Paragraph(heading, styles["Heading3"])
        )

        if items:

            for item in items:

                content.append(
                    Paragraph(f"- {item}", styles["Normal"])
                )

        else:

            content.append(
                Paragraph("None identified", styles["Normal"])
            )

    document.build(content)

    pdf_data = buffer.getvalue()

    buffer.close()

    return pdf_data
