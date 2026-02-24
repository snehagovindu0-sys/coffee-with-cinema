from flask import Flask, render_template, request, send_file
import requests
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
import os

app = Flask(__name__)

API_KEY = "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"
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def generate_content(idea):
    prompt = f"""
Create the following for this film idea:

{idea}

1) Properly formatted 3-scene screenplay (industry standard format)
2) Character profiles with motivations and arcs
3) Sound design recommendations for each scene

IMPORTANT:
- No markdown
- No * symbols
- Plain text only
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "mistralai/mistral-7b-instruct",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(OPENROUTER_URL, headers=headers, json=data)

    if response.status_code == 200:
        raw_text = response.json()["choices"][0]["message"]["content"]
        return raw_text.replace("*", "").strip()
    else:
        return "Error generating content."


def create_pdf(content):
    filename = "Coffee_with_Cinema_Output.pdf"
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    story = []

    normal_style = styles["Normal"]
    normal_style.fontName = "Courier"
    normal_style.fontSize = 10

    lines = content.split("\n")

    for line in lines:
        story.append(Paragraph(line, normal_style))
        story.append(Spacer(1, 0.2 * inch))

    doc.build(story)

    return filename


@app.route("/", methods=["GET", "POST"])
def index():
    content = ""

    if request.method == "POST":
        idea = request.form.get("idea")

        if idea:
            content = generate_content(idea)

    return render_template("index.html", content=content)


@app.route("/download", methods=["POST"])
def download():
    content = request.form.get("content")

    if content:
        filename = create_pdf(content)
        return send_file(filename, as_attachment=True)

    return "Nothing to download."


if __name__ == "__main__":
    app.run(debug=True)