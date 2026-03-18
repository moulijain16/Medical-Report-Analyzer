import os
from flask import Flask, request, render_template, redirect, url_for, flash
from werkzeug.utils import secure_filename
from cbc_analyzer import analyze_cbc, get_summary, extract_text_from_pdf

app = Flask(__name__)
app.secret_key = "medical_analyzer_secret_key"

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
ALLOWED_EXTENSIONS = {"pdf", "txt"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    manual_text = request.form.get("manual_text", "").strip()
    text = ""

    # Check if file was uploaded
    if "file" in request.files:
        file = request.files["file"]

        if file and file.filename != "" and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(filepath)

            try:
                if filename.lower().endswith(".pdf"):
                    text = extract_text_from_pdf(filepath)
                else:
                    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                        text = f.read()
            except Exception as e:
                flash(f"Error reading file: {str(e)}")
                return redirect(url_for("index"))

    # If no file use manual text
    if not text.strip() and manual_text:
        text = manual_text

    # If still nothing
    if not text.strip():
        flash("Please upload a PDF file or paste report text.")
        return redirect(url_for("index"))

    # Analyze the CBC
    results = analyze_cbc(text)
    summary = get_summary(results)

    if not results:
        flash("No CBC parameters found. Please check your report.")
        return redirect(url_for("index"))

    # Count stats
    stats = {
        "total": len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high": sum(1 for r in results if r["status"] == "High"),
        "low": sum(1 for r in results if r["status"] == "Low"),
    }

    return render_template("result.html", results=results, summary=summary, stats=stats)


@app.route("/demo", methods=["GET"])
def demo():
    sample_text = """
    COMPLETE BLOOD COUNT REPORT

    Hemoglobin        : 10.5  g/dL
    Total WBC Count   : 12500 cells/uL
    Neutrophils       : 78 %
    Lymphocytes       : 15 %
    Eosinophils       : 5  %
    Monocytes         : 2  %
    Basophils         : 0  %

    Absolute Neutrophils  : 9750
    Absolute Lymphocytes  : 1875
    Absolute Eosinophils  : 625
    Absolute Monocytes    : 250

    RBC Count         : 3.8  million/uL
    MCV               : 75.0 fL
    MCH               : 24.5 pg
    MCHC              : 29.0 g/dL
    HCT               : 32.0 %
    RDW-CV            : 16.5 %
    RDW-SD            : 58.0 fL

    Platelet Count    : 420000
    PCT               : 0.55 %
    MPV               : 11.0 fL
    PDW               : 12.5 fL
    """

    results = analyze_cbc(sample_text)
    summary = get_summary(results)

    stats = {
        "total": len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high": sum(1 for r in results if r["status"] == "High"),
        "low": sum(1 for r in results if r["status"] == "Low"),
    }

    return render_template("result.html", results=results, summary=summary, stats=stats, is_demo=True)


if __name__ == "__main__":
    app.run(debug=True, port=5000)