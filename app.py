from __future__ import annotations

from flask import Flask, jsonify, render_template, request, send_file
from io import BytesIO

from core.curriculum import CurriculumInput, generate_curriculum
from core.pdf_export import build_curriculum_pdf

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/generate")
def api_generate():
    payload = request.get_json(force=True)
    curriculum_input = CurriculumInput(
        skill=payload["skill"],
        education_level=payload["education_level"],
        semesters=int(payload["semesters"]),
        weekly_hours=int(payload["weekly_hours"]),
        industry_focus=payload["industry_focus"],
    )
    curriculum = generate_curriculum(curriculum_input)
    return jsonify(curriculum)


@app.post("/api/export-pdf")
def api_export_pdf():
    curriculum = request.get_json(force=True)
    pdf_bytes = build_curriculum_pdf(curriculum)
    return send_file(
        BytesIO(pdf_bytes),
        mimetype="application/pdf",
        as_attachment=True,
        download_name="genai_curriculum.pdf",
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
