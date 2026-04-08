import re
import spacy
from reference_ranges import CBC_REFERENCE_RANGES

nlp = spacy.load("en_core_web_sm")

KFT_REFERENCE_RANGES = {

    "creatinine": {
        "display_name": "Creatinine",
        "unit": "mg/dL",
        "default": (0.7, 1.3),
        "explanation": {
            "normal": "Creatinine level is normal. Kidneys are filtering well.",
            "low": "Low creatinine may indicate low muscle mass.",
            "high": "High creatinine may indicate kidney damage or disease."
        }
    },

    "urea": {
        "display_name": "Urea",
        "unit": "mg/dL",
        "default": (15, 45),
        "explanation": {
            "normal": "Urea level is normal.",
            "low": "Low urea may indicate liver disease or malnutrition.",
            "high": "High urea may indicate kidney disease or dehydration."
        }
    },

    "bun": {
        "display_name": "BUN (Blood Urea Nitrogen)",
        "unit": "mg/dL",
        "default": (7, 20),
        "explanation": {
            "normal": "Blood urea nitrogen is normal.",
            "low": "Low BUN may indicate liver disease.",
            "high": "High BUN may indicate kidney disease or dehydration."
        }
    },

    "uric_acid": {
        "display_name": "Uric Acid",
        "unit": "mg/dL",
        "default": (3.5, 7.2),
        "explanation": {
            "normal": "Uric acid level is normal.",
            "low": "Low uric acid is generally not significant.",
            "high": "High uric acid may indicate gout or kidney disease."
        }
    },

    "sodium": {
        "display_name": "Sodium",
        "unit": "mEq/L",
        "default": (136, 145),
        "explanation": {
            "normal": "Sodium level is normal.",
            "low": "Low sodium may indicate overhydration or kidney disease.",
            "high": "High sodium may indicate dehydration."
        }
    },

    "potassium": {
        "display_name": "Potassium",
        "unit": "mEq/L",
        "default": (3.5, 5.1),
        "explanation": {
            "normal": "Potassium level is normal.",
            "low": "Low potassium may cause muscle weakness.",
            "high": "High potassium may affect heart function."
        }
    },

    "calcium": {
        "display_name": "Calcium",
        "unit": "mg/dL",
        "default": (8.5, 10.5),
        "explanation": {
            "normal": "Calcium level is normal.",
            "low": "Low calcium may indicate parathyroid issues.",
            "high": "High calcium may indicate hyperparathyroidism."
        }
    },

    "egfr": {
        "display_name": "eGFR",
        "unit": "mL/min",
        "default": (60, 120),
        "explanation": {
            "normal": "Kidney filtration rate is normal.",
            "low": "Low eGFR indicates reduced kidney function.",
            "high": "eGFR is normal to high range."
        }
    },

    "chloride": {
        "display_name": "Chloride",
        "unit": "mEq/L",
        "default": (98, 107),
        "explanation": {
            "normal": "Chloride level is normal.",
            "low": "Low chloride may indicate vomiting or kidney disease.",
            "high": "High chloride may indicate dehydration."
        }
    },

    "phosphorus": {
        "display_name": "Phosphorus",
        "unit": "mg/dL",
        "default": (2.5, 4.5),
        "explanation": {
            "normal": "Phosphorus level is normal.",
            "low": "Low phosphorus may indicate malnutrition.",
            "high": "High phosphorus may indicate kidney disease."
        }
    },

}


KFT_PATTERNS = {

    "creatinine": [
        r"creatinine[^0-9]*([0-9]+\.?[0-9]*)",
        r"creat[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.creatinine[^0-9]*([0-9]+\.?[0-9]*)",
        r"serum\s+creatinine[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "urea": [
        r"blood\s+urea[^0-9]*([0-9]+\.?[0-9]*)",
        r"\burea\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"serum\s+urea[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "bun": [
        r"\bbun\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"blood\s+urea\s+nitrogen[^0-9]*([0-9]+\.?[0-9]*)",
        r"urea\s+nitrogen[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "uric_acid": [
        r"uric\s+acid[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.uric[^0-9]*([0-9]+\.?[0-9]*)",
        r"serum\s+uric[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "sodium": [
        r"sodium[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bna\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.sodium[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "potassium": [
        r"potassium[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bk\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.potassium[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "calcium": [
        r"calcium[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bca\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.calcium[^0-9]*([0-9]+\.?[0-9]*)",
        r"serum\s+calcium[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "egfr": [
        r"\begfr\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"estimated\s+gfr[^0-9]*([0-9]+\.?[0-9]*)",
        r"glomerular\s+filtration[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "chloride": [
        r"chloride[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bcl\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.chloride[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "phosphorus": [
        r"phosphorus[^0-9]*([0-9]+\.?[0-9]*)",
        r"phosphate[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bphos\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

}


KFT_NLP_SYNONYMS = {
    "creatinine":  ["creatinine", "creat", "serum creatinine"],
    "urea":        ["urea", "blood urea", "serum urea"],
    "bun":         ["bun", "blood urea nitrogen", "urea nitrogen"],
    "uric_acid":   ["uric acid", "serum uric acid"],
    "sodium":      ["sodium", "na"],
    "potassium":   ["potassium", "k"],
    "calcium":     ["calcium", "ca", "serum calcium"],
    "egfr":        ["egfr", "estimated gfr", "glomerular filtration rate"],
    "chloride":    ["chloride", "cl"],
    "phosphorus":  ["phosphorus", "phosphate", "phos"],
}


def extract_kft_parameters(text):
    text_lower = text.lower()
    results = {}

    # Step 1 — Regex
    for param_key, patterns in KFT_PATTERNS.items():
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

    # Step 2 — NLP for missed parameters
    lines = text_lower.split("\n")
    for line in lines:
        line = line.strip()
        if not line:
            continue
        for param_key, synonyms in KFT_NLP_SYNONYMS.items():
            if param_key in results:
                continue
            for synonym in synonyms:
                if synonym in line:
                    numbers = re.findall(r"([0-9]+\.?[0-9]*)", line)
                    if numbers:
                        try:
                            value = float(numbers[0])
                            if value > 0:
                                results[param_key] = value
                                break
                        except ValueError:
                            continue

    return results


def classify_kft_status(param_key, value):
    ref = KFT_REFERENCE_RANGES.get(param_key)
    if not ref:
        return "Unknown", None, None
    low, high = ref["default"]
    if value < low:
        return "Low", low, high
    elif value > high:
        return "High", low, high
    else:
        return "Normal", low, high


def analyze_kft(text):
    extracted = extract_kft_parameters(text)
    analysis_results = []

    for param_key, value in extracted.items():
        ref = KFT_REFERENCE_RANGES.get(param_key)
        if not ref:
            continue
        status, low, high = classify_kft_status(param_key, value)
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


def get_kft_summary(results):
    if not results:
        return "No KFT parameters could be extracted from the report."

    total = len(results)
    normal = sum(1 for r in results if r["status"] == "Normal")
    high = sum(1 for r in results if r["status"] == "High")
    low = sum(1 for r in results if r["status"] == "Low")

    summary = f"Analyzed {total} KFT parameters. "
    parts = []
    if normal:
        parts.append(f"{normal} are normal")
    if high:
        parts.append(f"{high} are high")
    if low:
        parts.append(f"{low} are low")
    summary += ", ".join(parts) + "."

    if high == 0 and low == 0:
        summary += " Your kidney function report looks completely normal."
    elif high + low <= 2:
        summary += " Minor abnormalities found. Please consult your doctor."
    else:
        summary += " Multiple abnormalities found. Please consult a doctor immediately."

    return summary