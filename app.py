from io import BytesIO
from flask import Flask, render_template, request, send_file
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate-pdf", methods=["POST"])
def generate_pdf():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip() or "No speech recorded."

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    _, height = letter

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, height - 60, "Voice Note Transcript")

    pdf.setFont("Helvetica", 11)
    y = height - 95
    for line in text.splitlines() or [text]:
        while len(line) > 85:
            pdf.drawString(50, y, line[:85])
            line = line[85:]
            y -= 18
            if y < 60:
                pdf.showPage()
                pdf.setFont("Helvetica", 11)
                y = height - 60
        pdf.drawString(50, y, line)
        y -= 18
        if y < 60:
            pdf.showPage()
            pdf.setFont("Helvetica", 11)
            y = height - 60

    pdf.save()
    buffer.seek(0)
    with open(r"E:\Projects\project 1\voice-note.pdf", "wb") as f:
        f.write(buffer.getvalue())
    return send_file(
        buffer,
        as_attachment=True,
        download_name="voice-note.pdf",
        mimetype="application/pdf",
    )


if __name__ == "__main__":
    app.run(debug=True)