from __future__ import annotations

from io import BytesIO
from typing import Any

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer


def build_curriculum_pdf(curriculum: dict[str, Any]) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, title=curriculum.get("program_title", "Curriculum"))
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph(curriculum["program_title"], styles["Title"]))
    story.append(Spacer(1, 8))
    story.append(Paragraph(f"Industry Focus: {curriculum['industry_focus']}", styles["Normal"]))
    story.append(Paragraph(f"Duration: {curriculum['duration']}", styles["Normal"]))
    story.append(Paragraph(f"Weekly Hours: {curriculum['weekly_hours']}", styles["Normal"]))
    story.append(Spacer(1, 12))

    for semester in curriculum["semesters"]:
        story.append(Paragraph(f"Semester {semester['semester']}", styles["Heading2"]))
        story.append(
            Paragraph(
                f"Suggested Weekly Hours: {semester['weekly_hours_suggestion']}",
                styles["Italic"],
            )
        )
        for course in semester["courses"]:
            story.append(Paragraph(f"{course['name']} ({course['credits']} credits)", styles["Heading3"]))
            story.append(Paragraph(course["description"], styles["Normal"]))
            story.append(Paragraph("Topics:", styles["Normal"]))
            for topic in course["topics"]:
                story.append(Paragraph(f"• {topic}", styles["Normal"]))
            story.append(Spacer(1, 8))

    story.append(Paragraph("Capstone Guidelines", styles["Heading2"]))
    for guideline in curriculum["capstone_guidelines"]:
        story.append(Paragraph(f"• {guideline}", styles["Normal"]))

    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
