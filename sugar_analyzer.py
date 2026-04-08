import re
import spacy

nlp = spacy.load("en_core_web_sm")

SUGAR_REFERENCE_RANGES = {

    "fasting_glucose": {
        "display_name": "Fasting Blood Glucose",
        "unit": "mg/dL",
        "default": (70, 100),
        "explanation": {
            "normal": "Fasting blood sugar is normal.",
            "low": "Low blood sugar may indicate hypoglycemia.",
            "high": "High fasting sugar may indicate diabetes or prediabetes."
        }
    },

    "pp_glucose": {
        "display_name": "Post Prandial Glucose (PP)",
        "unit": "mg/dL",
        "default": (70, 140),
        "explanation": {
            "normal": "Post meal blood sugar is normal.",
            "low": "Low PP sugar may indicate hypoglycemia.",
            "high": "High PP sugar may indicate diabetes."
        }
    },

    "random_glucose": {
        "display_name": "Random Blood Glucose",
        "unit": "mg/dL",
        "default": (70, 140),
        "explanation": {
            "normal": "Random blood sugar is normal.",
            "low": "Low random sugar may indicate hypoglycemia.",
            "high": "High random sugar may indicate diabetes."
        }
    },

    "hba1c": {
        "display_name": "HbA1c",
        "unit": "%",
        "default": (4.0, 5.6),
        "explanation": {
            "normal": "HbA1c is normal. Blood sugar control is good.",
            "low": "Low HbA1c is generally not significant.",
            "high": "High HbA1c indicates poor blood sugar control over 3 months."
        }
    },

    "insulin": {
        "display_name": "Insulin (Fasting)",
        "unit": "uIU/mL",
        "default": (2.6, 24.9),
        "explanation": {
            "normal": "Insulin level is normal.",
            "low": "Low insulin may indicate type 1 diabetes.",
            "high": "High insulin may indicate insulin resistance."
        }
    },

}

SUGAR_PATTERNS = {

    "fasting_glucose": [
        r"fasting\s+(?:blood\s+)?(?:glucose|sugar)[^0-9]*([0-9]+\.?[0-9]*)",
        r"fbs[^0-9]*([0-9]+\.?[0-9]*)",
        r"fbg[^0-9]*([0-9]+\.?[0-9]*)",
        r"glucose\s*,?\s*fasting[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "pp_glucose": [
        r"post\s*prandial[^0-9]*([0-9]+\.?[0-9]*)",
        r"pp\s+(?:blood\s+)?(?:glucose|sugar)[^0-9]*([0-9]+\.?[0-9]*)",
        r"ppbs[^0-9]*([0-9]+\.?[0-9]*)",
        r"2\s*hour\s*(?:pp|post)[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "random_glucose": [
        r"random\s+(?:blood\s+)?(?:glucose|sugar)[^0-9]*([0-9]+\.?[0-9]*)",
        r"rbs[^0-9]*([0-9]+\.?[0-9]*)",
        r"rbg[^0-9]*([0-9]+\.?[0-9]*)",
        r"glucose\s*,?\s*random[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "hba1c": [
        r"hba1c[^0-9]*([0-9]+\.?[0-9]*)",
        r"hb\s*a1c[^0-9]*([0-9]+\.?[0-9]*)",
        r"glycated\s+h(?:ae?moglobin|b)[^0-9]*([0-9]+\.?[0-9]*)",
        r"glycosylated[^0-9]*([0-9]+\.?[0-9]*)",
        r"a1c[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "insulin": [
        r"insulin\s*(?:fasting)?[^0-9]*([0-9]+\.?[0-9]*)",
        r"fasting\s+insulin[^0-9]*([0-9]+\.?[0-9]*)",
    ],

}

SUGAR_NLP_SYNONYMS = {
    "fasting_glucose": ["fasting glucose", "fasting blood sugar", "fbs", "fbg"],
    "pp_glucose":      ["post prandial", "pp glucose", "ppbs", "2 hour pp"],
    "random_glucose":  ["random glucose", "random blood sugar", "rbs", "rbg"],
    "hba1c":           ["hba1c", "hb a1c", "a1c", "glycated hemoglobin", "glycosylated"],
    "insulin":         ["insulin", "fasting insulin"],
}


def extract_sugar_parameters(text):
    text_lower = text.lower()
    results = {}

    for param_key, patterns in SUGAR_PATTERNS.items():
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
        for param_key, synonyms in SUGAR_NLP_SYNONYMS.items():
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


def classify_sugar_status(param_key, value):
    ref = SUGAR_REFERENCE_RANGES.get(param_key)
    if not ref:
        return "Unknown", None, None
    low, high = ref["default"]
    if value < low:
        return "Low", low, high
    elif value > high:
        return "High", low, high
    else:
        return "Normal", low, high


def analyze_sugar(text):
    extracted = extract_sugar_parameters(text)
    analysis_results = []

    for param_key, value in extracted.items():
        ref = SUGAR_REFERENCE_RANGES.get(param_key)
        if not ref:
            continue
        status, low, high = classify_sugar_status(param_key, value)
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


def get_sugar_summary(results):
    if not results:
        return "No Blood Sugar parameters could be extracted from the report."
    total = len(results)
    normal = sum(1 for r in results if r["status"] == "Normal")
    high = sum(1 for r in results if r["status"] == "High")
    low = sum(1 for r in results if r["status"] == "Low")
    summary = f"Analyzed {total} Blood Sugar parameters. "
    parts = []
    if normal: parts.append(f"{normal} are normal")
    if high: parts.append(f"{high} are high")
    if low: parts.append(f"{low} are low")
    summary += ", ".join(parts) + "."
    if high == 0 and low == 0:
        summary += " Your blood sugar report looks completely normal."
    elif high + low <= 2:
        summary += " Minor abnormalities found. Please consult your doctor."
    else:
        summary += " Multiple abnormalities found. Please consult a doctor immediately."
    return summary