import os
from flask import Flask, request, render_template, redirect, url_for, flash
from werkzeug.utils import secure_filename
from cbc_analyzer import analyze_cbc, get_summary, extract_text_from_pdf
from lft_analyzer import analyze_lft, get_lft_summary
from kft_analyzer import analyze_kft, get_kft_summary
from sugar_analyzer import analyze_sugar, get_sugar_summary
from lipid_analyzer import analyze_lipid, get_lipid_summary
from thyroid_analyzer import analyze_thyroid, get_thyroid_summary
from root_causes import get_root_causes

app = Flask(__name__)
app.secret_key = "medical_analyzer_secret_key"

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
ALLOWED_EXTENSIONS = {"pdf", "txt"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def detect_report_type(text):
    text_lower = text.lower()

    cbc_keywords     = ["hemoglobin", "wbc", "rbc", "platelet",
                        "neutrophil", "lymphocyte", "hematocrit"]
    lft_keywords     = ["sgpt", "sgot", "bilirubin", "albumin",
                        "alkaline phosphatase", "liver"]
    kft_keywords     = ["creatinine", "urea", "bun", "uric acid",
                        "kidney", "egfr", "gfr"]
    sugar_keywords   = ["glucose", "hba1c", "fasting sugar",
                        "blood sugar", "ppbs", "diabetes"]
    lipid_keywords   = ["cholesterol", "triglyceride", "hdl",
                        "ldl", "vldl", "lipid"]
    thyroid_keywords = ["tsh", "t3", "t4", "thyroid",
                        "triiodothyronine", "thyroxine"]

    scores = {
        "CBC":     sum(1 for w in cbc_keywords if w in text_lower),
        "LFT":     sum(1 for w in lft_keywords if w in text_lower),
        "KFT":     sum(1 for w in kft_keywords if w in text_lower),
        "SUGAR":   sum(1 for w in sugar_keywords if w in text_lower),
        "LIPID":   sum(1 for w in lipid_keywords if w in text_lower),
        "THYROID": sum(1 for w in thyroid_keywords if w in text_lower),
    }

    return max(scores, key=scores.get)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    text = ""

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

    if not text.strip():
        flash("Please upload a PDF file.")
        return redirect(url_for("index"))

    report_type = detect_report_type(text)

    if report_type == "LFT":
        results = analyze_lft(text)
        summary = get_lft_summary(results)
        report_title = "Liver Function Test (LFT)"
    elif report_type == "KFT":
        results = analyze_kft(text)
        summary = get_kft_summary(results)
        report_title = "Kidney Function Test (KFT)"
    elif report_type == "SUGAR":
        results = analyze_sugar(text)
        summary = get_sugar_summary(results)
        report_title = "Blood Sugar Report"
    elif report_type == "LIPID":
        results = analyze_lipid(text)
        summary = get_lipid_summary(results)
        report_title = "Lipid Profile"
    elif report_type == "THYROID":
        results = analyze_thyroid(text)
        summary = get_thyroid_summary(results)
        report_title = "Thyroid Function Test"
    else:
        results = analyze_cbc(text)
        summary = get_summary(results)
        report_title = "Complete Blood Count (CBC)"

    if not results:
        flash("No parameters found. Please check your report.")
        return redirect(url_for("index"))
    # Add root causes to each result
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])

    stats = {
        "total":  len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high":   sum(1 for r in results if r["status"] == "High"),
        "low":    sum(1 for r in results if r["status"] == "Low"),
    }
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])
    return render_template("result.html",
                           results=results,
                           summary=summary,
                           stats=stats,
                           report_type=report_type,
                           report_title=report_title)


@app.route("/demo/cbc", methods=["GET"])
def demo_cbc():
    sample_text = """
    Hemoglobin : 10.5  g/dL
    Total WBC Count : 12500
    Neutrophils : 78%
    Lymphocytes : 15%
    Eosinophils : 5%
    Monocytes : 2%
    Basophils : 0%
    RBC Count : 3.8
    MCV : 75.0
    MCH : 24.5
    MCHC : 29.0
    HCT : 32.0
    Platelet Count : 420000
    MPV : 11.0
    """
    results = analyze_cbc(sample_text)
    summary = get_summary(results)
    stats = {
        "total":  len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high":   sum(1 for r in results if r["status"] == "High"),
        "low":    sum(1 for r in results if r["status"] == "Low"),
    }
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])
    return render_template("result.html", results=results, summary=summary,
                           stats=stats, report_type="CBC",
                           report_title="Complete Blood Count (CBC)", is_demo=True)


@app.route("/demo/lft", methods=["GET"])
def demo_lft():
    sample_text = """
    SGOT : 55 U/L
    SGPT : 72 U/L
    ALP : 160 U/L
    Total Bilirubin : 1.8
    Direct Bilirubin : 0.5
    Indirect Bilirubin : 1.3
    Total Protein : 6.2
    Albumin : 3.2
    Globulin : 3.0
    GGT : 60
    """
    results = analyze_lft(sample_text)
    summary = get_lft_summary(results)
    stats = {
        "total":  len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high":   sum(1 for r in results if r["status"] == "High"),
        "low":    sum(1 for r in results if r["status"] == "Low"),
    }
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])
    return render_template("result.html", results=results, summary=summary,
                           stats=stats, report_type="LFT",
                           report_title="Liver Function Test (LFT)", is_demo=True)


@app.route("/demo/kft", methods=["GET"])
def demo_kft():
    sample_text = """
    Creatinine : 1.8 mg/dL
    Urea : 55 mg/dL
    BUN : 25 mg/dL
    Uric Acid : 8.5 mg/dL
    Sodium : 138 mEq/L
    Potassium : 4.2 mEq/L
    Calcium : 9.0 mg/dL
    eGFR : 55 mL/min
    """
    results = analyze_kft(sample_text)
    summary = get_kft_summary(results)
    stats = {
        "total":  len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high":   sum(1 for r in results if r["status"] == "High"),
        "low":    sum(1 for r in results if r["status"] == "Low"),
    }
    # Add root causes to each result
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])
    return render_template("result.html", results=results, summary=summary,
                           stats=stats, report_type="KFT",
                           report_title="Kidney Function Test (KFT)", is_demo=True)


@app.route("/demo/sugar", methods=["GET"])
def demo_sugar():
    sample_text = """
    Fasting Blood Glucose : 126 mg/dL
    Post Prandial Glucose : 210 mg/dL
    HbA1c : 7.5 %
    """
    results = analyze_sugar(sample_text)
    summary = get_sugar_summary(results)
    stats = {
        "total":  len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high":   sum(1 for r in results if r["status"] == "High"),
        "low":    sum(1 for r in results if r["status"] == "Low"),
    }
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])
    return render_template("result.html", results=results, summary=summary,
                           stats=stats, report_type="SUGAR",
                           report_title="Blood Sugar Report", is_demo=True)


@app.route("/demo/lipid", methods=["GET"])
def demo_lipid():
    sample_text = """
    Total Cholesterol : 220 mg/dL
    Triglycerides : 180 mg/dL
    HDL Cholesterol : 38 mg/dL
    LDL Cholesterol : 145 mg/dL
    VLDL : 36 mg/dL
    """
    results = analyze_lipid(sample_text)
    summary = get_lipid_summary(results)
    stats = {
        "total":  len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high":   sum(1 for r in results if r["status"] == "High"),
        "low":    sum(1 for r in results if r["status"] == "Low"),
    }
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])
    return render_template("result.html", results=results, summary=summary,
                           stats=stats, report_type="LIPID",
                           report_title="Lipid Profile", is_demo=True)


@app.route("/demo/thyroid", methods=["GET"])
def demo_thyroid():
    sample_text = """
    TSH : 6.5 mIU/L
    T3 : 75 ng/dL
    T4 : 4.5 ug/dL
    Free T3 : 2.0 pg/mL
    Free T4 : 0.7 ng/dL
    """
    results = analyze_thyroid(sample_text)
    summary = get_thyroid_summary(results)
    stats = {
        "total":  len(results),
        "normal": sum(1 for r in results if r["status"] == "Normal"),
        "high":   sum(1 for r in results if r["status"] == "High"),
        "low":    sum(1 for r in results if r["status"] == "Low"),
    }
    for r in results:
        r["causes"] = get_root_causes(r["key"], r["status"])
    return render_template("result.html", results=results, summary=summary,
                           stats=stats, report_type="THYROID",
                           report_title="Thyroid Function Test", is_demo=True)


if __name__ == "__main__":
    app.run(debug=True, port=5000)