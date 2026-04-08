import re
import spacy

nlp = spacy.load("en_core_web_sm")

THYROID_REFERENCE_RANGES = {

    "tsh": {
        "display_name": "TSH",
        "unit": "mIU/L",
        "default": (0.4, 4.0),
        "explanation": {
            "normal": "TSH level is normal. Thyroid is functioning well.",
            "low": "Low TSH may indicate hyperthyroidism.",
            "high": "High TSH may indicate hypothyroidism."
        }
    },

    "t3": {
        "display_name": "T3 (Triiodothyronine)",
        "unit": "ng/dL",
        "default": (80, 200),
        "explanation": {
            "normal": "T3 level is normal.",
            "low": "Low T3 may indicate hypothyroidism.",
            "high": "High T3 may indicate hyperthyroidism."
        }
    },

    "t4": {
        "display_name": "T4 (Thyroxine)",
        "unit": "ug/dL",
        "default": (5.1, 14.1),
        "explanation": {
            "normal": "T4 level is normal.",
            "low": "Low T4 may indicate hypothyroidism.",
            "high": "High T4 may indicate hyperthyroidism."
        }
    },

    "free_t3": {
        "display_name": "Free T3",
        "unit": "pg/mL",
        "default": (2.3, 4.2),
        "explanation": {
            "normal": "Free T3 level is normal.",
            "low": "Low free T3 may indicate hypothyroidism.",
            "high": "High free T3 may indicate hyperthyroidism."
        }
    },

    "free_t4": {
        "display_name": "Free T4",
        "unit": "ng/dL",
        "default": (0.8, 1.8),
        "explanation": {
            "normal": "Free T4 level is normal.",
            "low": "Low free T4 may indicate hypothyroidism.",
            "high": "High free T4 may indicate hyperthyroidism."
        }
    },

}

THYROID_PATTERNS = {

    "tsh": [
        r"\btsh\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"thyroid\s+stimulating[^0-9]*([0-9]+\.?[0-9]*)",
        r"thyrotropin[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "t3": [
        r"\bt3\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"triiodothyronine[^0-9]*([0-9]+\.?[0-9]*)",
        r"total\s+t3[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "t4": [
        r"\bt4\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"thyroxine[^0-9]*([0-9]+\.?[0-9]*)",
        r"total\s+t4[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "free_t3": [
        r"free\s+t3[^0-9]*([0-9]+\.?[0-9]*)",
        r"ft3[^0-9]*([0-9]+\.?[0-9]*)",
        r"free\s+triiodothyronine[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "free_t4": [
        r"free\s+t4[^0-9]*([0-9]+\.?[0-9]*)",
        r"ft4[^0-9]*([0-9]+\.?[0-9]*)",
        r"free\s+thyroxine[^0-9]*([0-9]+\.?[0-9]*)",
    ],

}

THYROID_NLP_SYNONYMS = {
    "tsh":     ["tsh", "thyroid stimulating hormone", "thyrotropin"],
    "t3":      ["t3", "triiodothyronine", "total t3"],
    "t4":      ["t4", "thyroxine", "total t4"],
    "free_t3": ["free t3", "ft3", "free triiodothyronine"],
    "free_t4": ["free t4", "ft4", "free thyroxine"],
}


def extract_thyroid_parameters(text):
    text_lower = text.lower()
    results = {}

    for param_key, patterns in THYROID_PATTERNS.items():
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
        for param_key, synonyms in THYROID_NLP_SYNONYMS.items():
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


def classify_thyroid_status(param_key, value):
    ref = THYROID_REFERENCE_RANGES.get(param_key)
    if not ref:
        return "Unknown", None, None
    low, high = ref["default"]
    if value < low:
        return "Low", low, high
    elif value > high:
        return "High", low, high
    else:
        return "Normal", low, high


def analyze_thyroid(text):
    extracted = extract_thyroid_parameters(text)
    analysis_results = []

    for param_key, value in extracted.items():
        ref = THYROID_REFERENCE_RANGES.get(param_key)
        if not ref:
            continue
        status, low, high = classify_thyroid_status(param_key, value)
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


def get_thyroid_summary(results):
    if not results:
        return "No Thyroid parameters could be extracted from the report."
    total = len(results)
    normal = sum(1 for r in results if r["status"] == "Normal")
    high = sum(1 for r in results if r["status"] == "High")
    low = sum(1 for r in results if r["status"] == "Low")
    summary = f"Analyzed {total} Thyroid parameters. "
    parts = []
    if normal: parts.append(f"{normal} are normal")
    if high: parts.append(f"{high} are high")
    if low: parts.append(f"{low} are low")
    summary += ", ".join(parts) + "."
    if high == 0 and low == 0:
        summary += " Your thyroid report looks completely normal."
    elif high + low <= 2:
        summary += " Minor abnormalities found. Please consult your doctor."
    else:
        summary += " Multiple abnormalities found. Please consult a doctor immediately."
    return summary