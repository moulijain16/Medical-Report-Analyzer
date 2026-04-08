import re
import spacy

nlp = spacy.load("en_core_web_sm")

LIPID_REFERENCE_RANGES = {

    "total_cholesterol": {
        "display_name": "Total Cholesterol",
        "unit": "mg/dL",
        "default": (0, 200),
        "explanation": {
            "normal": "Total cholesterol is normal.",
            "low": "Low cholesterol is generally not significant.",
            "high": "High cholesterol increases risk of heart disease."
        }
    },

    "triglycerides": {
        "display_name": "Triglycerides",
        "unit": "mg/dL",
        "default": (0, 150),
        "explanation": {
            "normal": "Triglyceride level is normal.",
            "low": "Low triglycerides are generally not significant.",
            "high": "High triglycerides may increase risk of heart disease."
        }
    },

    "hdl": {
        "display_name": "HDL Cholesterol (Good)",
        "unit": "mg/dL",
        "default": (40, 60),
        "explanation": {
            "normal": "HDL good cholesterol is normal.",
            "low": "Low HDL increases risk of heart disease.",
            "high": "High HDL is generally good for heart health."
        }
    },

    "ldl": {
        "display_name": "LDL Cholesterol (Bad)",
        "unit": "mg/dL",
        "default": (0, 100),
        "explanation": {
            "normal": "LDL bad cholesterol is normal.",
            "low": "Low LDL is generally good.",
            "high": "High LDL increases risk of heart disease."
        }
    },

    "vldl": {
        "display_name": "VLDL Cholesterol",
        "unit": "mg/dL",
        "default": (2, 30),
        "explanation": {
            "normal": "VLDL cholesterol is normal.",
            "low": "Low VLDL is generally not significant.",
            "high": "High VLDL may indicate high triglycerides."
        }
    },

    "chol_hdl_ratio": {
        "display_name": "Cholesterol / HDL Ratio",
        "unit": "",
        "default": (0, 5),
        "explanation": {
            "normal": "Cholesterol to HDL ratio is normal.",
            "low": "Low ratio is generally good.",
            "high": "High ratio may indicate increased heart disease risk."
        }
    },

}

LIPID_PATTERNS = {

    "total_cholesterol": [
        r"total\s+cholesterol[^0-9]*([0-9]+\.?[0-9]*)",
        r"cholesterol\s*,?\s*total[^0-9]*([0-9]+\.?[0-9]*)",
        r"\btc\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "triglycerides": [
        r"triglyceride[^0-9]*([0-9]+\.?[0-9]*)",
        r"\btg\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"triacylglycerol[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "hdl": [
        r"hdl[^0-9]*([0-9]+\.?[0-9]*)",
        r"high\s+density[^0-9]*([0-9]+\.?[0-9]*)",
        r"hdl\s+cholesterol[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "ldl": [
        r"ldl[^0-9]*([0-9]+\.?[0-9]*)",
        r"low\s+density[^0-9]*([0-9]+\.?[0-9]*)",
        r"ldl\s+cholesterol[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "vldl": [
        r"vldl[^0-9]*([0-9]+\.?[0-9]*)",
        r"very\s+low\s+density[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "chol_hdl_ratio": [
        r"chol.*hdl.*ratio[^0-9]*([0-9]+\.?[0-9]*)",
        r"cholesterol.*ratio[^0-9]*([0-9]+\.?[0-9]*)",
    ],

}

LIPID_NLP_SYNONYMS = {
    "total_cholesterol": ["total cholesterol", "cholesterol total", "tc"],
    "triglycerides":     ["triglycerides", "triglyceride", "tg"],
    "hdl":               ["hdl", "high density lipoprotein", "hdl cholesterol"],
    "ldl":               ["ldl", "low density lipoprotein", "ldl cholesterol"],
    "vldl":              ["vldl", "very low density lipoprotein"],
    "chol_hdl_ratio":    ["cholesterol hdl ratio", "chol hdl ratio"],
}


def extract_lipid_parameters(text):
    text_lower = text.lower()
    results = {}

    for param_key, patterns in LIPID_PATTERNS.items():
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

    lines = text_lower.split("\n")
    for line in lines:
        line = line.strip()
        if not line:
            continue
        for param_key, synonyms in LIPID_NLP_SYNONYMS.items():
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


def classify_lipid_status(param_key, value):
    ref = LIPID_REFERENCE_RANGES.get(param_key)
    if not ref:
        return "Unknown", None, None
    low, high = ref["default"]
    if value < low:
        return "Low", low, high
    elif value > high:
        return "High", low, high
    else:
        return "Normal", low, high


def analyze_lipid(text):
    extracted = extract_lipid_parameters(text)
    analysis_results = []

    for param_key, value in extracted.items():
        ref = LIPID_REFERENCE_RANGES.get(param_key)
        if not ref:
            continue
        status, low, high = classify_lipid_status(param_key, value)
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


def get_lipid_summary(results):
    if not results:
        return "No Lipid parameters could be extracted from the report."
    total = len(results)
    normal = sum(1 for r in results if r["status"] == "Normal")
    high = sum(1 for r in results if r["status"] == "High")
    low = sum(1 for r in results if r["status"] == "Low")
    summary = f"Analyzed {total} Lipid parameters. "
    parts = []
    if normal: parts.append(f"{normal} are normal")
    if high: parts.append(f"{high} are high")
    if low: parts.append(f"{low} are low")
    summary += ", ".join(parts) + "."
    if high == 0 and low == 0:
        summary += " Your lipid profile looks completely normal."
    elif high + low <= 2:
        summary += " Minor abnormalities found. Please consult your doctor."
    else:
        summary += " Multiple abnormalities found. Please consult a doctor immediately."
    return summary