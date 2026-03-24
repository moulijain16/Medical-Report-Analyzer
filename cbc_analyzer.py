import re
import spacy
from reference_ranges import CBC_REFERENCE_RANGES

# Load NLP model
nlp = spacy.load("en_core_web_sm")

PARAMETER_PATTERNS = {

    "hemoglobin": [
        r"h(?:ae?moglobin|b|gb)[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "wbc": [
        r"white\s+blood\s+cell[^0-9]*([0-9]+\.?[0-9]*)",
        r"wbc[^0-9]*([0-9]+\.?[0-9]*)",
        r"total\s+leukocyte[^0-9]*([0-9]+\.?[0-9]*)",
        r"\btlc\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"leucocyte[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "neutrophils": [
        r"neutrophil\s*\(?neut\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"neutrophils?[^0-9]*([0-9]+\.?[0-9]*)",
        r"polymorphs?[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "lymphocytes": [
        r"lymphocyte\s*\(?lymph\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"lymphocytes?[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "eosinophils": [
        r"eosinophil\s*\(?eos\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"eosinophils?[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "monocytes": [
        r"monocyte\s*\(?mono\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"monocytes?[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "basophils": [
        r"basophil\s*\(?baso\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"basophils?[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "rbc": [
        r"red\s+blood\s+cell\s*\(?rbc\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"\brbc\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"erythrocyte[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "mcv": [
        r"mean\s+cell\s+volume\s*\(?mcv\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bmcv\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"mean\s+corp.*vol[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "mch": [
        r"mean\s+cell\s+h(?:ae?moglobin|b)\s*\(?mch\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bmch\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "mchc": [
        r"mean\s+cell\s+h[^0-9]*conc[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bmchc\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "hct": [
        r"hematocrit\s*\(?hct\)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"haematocrit[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bhct\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bpcv\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"packed\s+cell[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "rdw_cv": [
        r"red\s+cell\s+dist[^0-9]*([0-9]+\.?[0-9]*)",
        r"rdw[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "platelets": [
        r"platelet\s+count[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bplt\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"thrombocyte[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "mpv": [
        r"mean\s+platelet\s+volume[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bmpv\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "abs_neutrophils": [
        r"neutrophil,?\s+absolute[^0-9]*([0-9]+\.?[0-9]*)",
        r"absolute\s+neutrophil[^0-9]*([0-9]+\.?[0-9]*)",
        r"abs.*neutrophil[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "abs_lymphocytes": [
        r"lymphocyte,?\s+absolute[^0-9]*([0-9]+\.?[0-9]*)",
        r"absolute\s+lymphocyte[^0-9]*([0-9]+\.?[0-9]*)",
        r"abs.*lymphocyte[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "abs_eosinophils": [
        r"eosinophil,?\s+absolute[^0-9]*([0-9]+\.?[0-9]*)",
        r"absolute\s+eosinophil[^0-9]*([0-9]+\.?[0-9]*)",
        r"abs.*eosinophil[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "abs_monocytes": [
        r"monocyte,?\s+absolute[^0-9]*([0-9]+\.?[0-9]*)",
        r"absolute\s+monocyte[^0-9]*([0-9]+\.?[0-9]*)",
        r"abs.*monocyte[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "abs_basophils": [
        r"basophil,?\s+absolute[^0-9]*([0-9]+\.?[0-9]*)",
        r"absolute\s+basophil[^0-9]*([0-9]+\.?[0-9]*)",
        r"abs.*basophil[^0-9]*([0-9]+\.?[0-9]*)",
    ],

}


# NLP synonyms — maps different words to our parameter keys
NLP_SYNONYMS = {
    "hemoglobin":     ["hemoglobin", "haemoglobin", "hgb", "hb"],
    "wbc":            ["wbc", "white blood cell", "leukocyte", "leucocyte", "tlc"],
    "neutrophils":    ["neutrophil", "neut", "polymorph"],
    "lymphocytes":    ["lymphocyte", "lymph"],
    "eosinophils":    ["eosinophil", "eos"],
    "monocytes":      ["monocyte", "mono"],
    "basophils":      ["basophil", "baso"],
    "rbc":            ["rbc", "red blood cell", "erythrocyte"],
    "mcv":            ["mcv", "mean cell volume", "mean corpuscular volume"],
    "mch":            ["mch", "mean cell hemoglobin", "mean corpuscular hemoglobin"],
    "mchc":           ["mchc", "mean cell hemoglobin concentration"],
    "hct":            ["hct", "hematocrit", "haematocrit", "pcv", "packed cell volume"],
    "rdw_cv":         ["rdw", "red cell distribution width", "red blood cell distribution"],
    "platelets":      ["platelet", "plt", "thrombocyte", "platelet count"],
    "mpv":            ["mpv", "mean platelet volume"],
    "abs_neutrophils":["absolute neutrophil", "neutrophil absolute"],
    "abs_lymphocytes":["absolute lymphocyte", "lymphocyte absolute"],
    "abs_eosinophils":["absolute eosinophil", "eosinophil absolute"],
    "abs_monocytes":  ["absolute monocyte", "monocyte absolute"],
    "abs_basophils":  ["absolute basophil", "basophil absolute"],
}


def extract_text_from_pdf(filepath):
    text = ""

    try:
        import pdfplumber
        with pdfplumber.open(filepath) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        if text.strip():
            return text
    except Exception:
        pass

    try:
        import PyPDF2
        with open(filepath, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        if text.strip():
            return text
    except Exception:
        pass

    try:
        import pytesseract
        from PIL import Image
        import pdf2image
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        images = pdf2image.convert_from_path(filepath)
        for image in images:
            text += pytesseract.image_to_string(image) + "\n"
    except Exception:
        pass

    return text


def extract_with_nlp(text):
    """Use NLP to extract parameters that regex missed."""
    results = {}
    doc = nlp(text.lower())

    # Process line by line
    lines = text.lower().split("\n")

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Check each parameter's synonyms
        for param_key, synonyms in NLP_SYNONYMS.items():
            if param_key in results:
                continue

            for synonym in synonyms:
                if synonym in line:
                    # Find number in this line
                    numbers = re.findall(r"([0-9]+\.?[0-9]*)", line)
                    if numbers:
                        try:
                            value = float(numbers[0])
                            # Ignore very small numbers like 0.0
                            if value > 0:
                                results[param_key] = value
                                break
                        except ValueError:
                            continue

    return results


def extract_parameters(text):
    """Extract using regex first then fill missing with NLP."""
    text_lower = text.lower()
    results = {}

    # Step 1 — Regex extraction
    for param_key, patterns in PARAMETER_PATTERNS.items():
        for pattern in patterns:
            match = re.search(pattern, text_lower)
            if match:
                raw_value = match.group(1).replace(",", "")
                try:
                    value = float(raw_value)
                    results[param_key] = value
                    break
                except ValueError:
                    continue

    # Step 2 — NLP extraction for any missed parameters
    nlp_results = extract_with_nlp(text)
    for param_key, value in nlp_results.items():
        if param_key not in results:
            results[param_key] = value

    return results


def classify_status(param_key, value):
    ref = CBC_REFERENCE_RANGES.get(param_key)
    if not ref:
        return "Unknown", None, None

    low, high = ref["default"]

    if value < low:
        return "Low", low, high
    elif value > high:
        return "High", low, high
    else:
        return "Normal", low, high


def analyze_cbc(text):
    extracted = extract_parameters(text)
    analysis_results = []

    for param_key, value in extracted.items():
        ref = CBC_REFERENCE_RANGES.get(param_key)
        if not ref:
            continue

        status, low, high = classify_status(param_key, value)
        explanation = ref["explanation"].get(status.lower(), "")

        analysis_results.append({
            "key": param_key,
            "name": ref["display_name"],
            "value": value,
            "unit": ref["unit"],
            "status": status,
            "range_low": low,
            "range_high": high,
            "explanation": explanation,
        })

    order = {"High": 0, "Low": 1, "Normal": 2}
    analysis_results.sort(key=lambda x: order.get(x["status"], 3))

    return analysis_results


def get_summary(results):
    if not results:
        return "No CBC parameters could be extracted from the report."

    total = len(results)
    normal = sum(1 for r in results if r["status"] == "Normal")
    high = sum(1 for r in results if r["status"] == "High")
    low = sum(1 for r in results if r["status"] == "Low")

    summary = f"Analyzed {total} CBC parameters. "

    parts = []
    if normal:
        parts.append(f"{normal} are normal")
    if high:
        parts.append(f"{high} are high")
    if low:
        parts.append(f"{low} are low")

    summary += ", ".join(parts) + "."

    if high == 0 and low == 0:
        summary += " Your CBC report looks completely normal."
    elif high + low <= 2:
        summary += " Minor abnormalities found. Please consult your doctor."
    else:
        summary += " Multiple abnormalities found. Please consult a doctor immediately."

    return summary