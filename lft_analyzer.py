import re
import spacy
from reference_ranges import CBC_REFERENCE_RANGES

nlp = spacy.load("en_core_web_sm")

LFT_REFERENCE_RANGES = {

    "sgot": {
        "display_name": "SGOT / AST",
        "unit": "U/L",
        "default": (10, 40),
        "explanation": {
            "normal": "Liver enzyme SGOT is normal. Liver is healthy.",
            "low": "Low SGOT is generally not significant.",
            "high": "High SGOT may indicate liver damage, hepatitis or heart problems."
        }
    },

    "sgpt": {
        "display_name": "SGPT / ALT",
        "unit": "U/L",
        "default": (7, 56),
        "explanation": {
            "normal": "Liver enzyme SGPT is normal. Liver is healthy.",
            "low": "Low SGPT is generally not significant.",
            "high": "High SGPT may indicate liver damage or hepatitis."
        }
    },

    "alp": {
        "display_name": "ALP",
        "unit": "U/L",
        "default": (44, 147),
        "explanation": {
            "normal": "Alkaline phosphatase is normal.",
            "low": "Low ALP may indicate malnutrition or hypothyroidism.",
            "high": "High ALP may indicate liver or bone disease."
        }
    },

    "total_bilirubin": {
        "display_name": "Total Bilirubin",
        "unit": "mg/dL",
        "default": (0.1, 1.2),
        "explanation": {
            "normal": "Total bilirubin is normal.",
            "low": "Low bilirubin is generally not significant.",
            "high": "High total bilirubin may indicate jaundice or liver disease."
        }
    },

    "direct_bilirubin": {
        "display_name": "Direct Bilirubin",
        "unit": "mg/dL",
        "default": (0.0, 0.3),
        "explanation": {
            "normal": "Direct bilirubin is normal.",
            "low": "Low direct bilirubin is generally not significant.",
            "high": "High direct bilirubin may indicate bile duct blockage."
        }
    },

    "indirect_bilirubin": {
        "display_name": "Indirect Bilirubin",
        "unit": "mg/dL",
        "default": (0.1, 1.0),
        "explanation": {
            "normal": "Indirect bilirubin is normal.",
            "low": "Low indirect bilirubin is generally not significant.",
            "high": "High indirect bilirubin may indicate hemolytic anemia."
        }
    },

    "total_protein": {
        "display_name": "Total Protein",
        "unit": "g/dL",
        "default": (6.0, 8.3),
        "explanation": {
            "normal": "Total protein level is normal.",
            "low": "Low total protein may indicate malnutrition or liver disease.",
            "high": "High total protein may indicate dehydration or bone marrow disorder."
        }
    },

    "albumin": {
        "display_name": "Albumin",
        "unit": "g/dL",
        "default": (3.5, 5.0),
        "explanation": {
            "normal": "Albumin level is normal.",
            "low": "Low albumin may indicate liver disease or malnutrition.",
            "high": "High albumin may indicate dehydration."
        }
    },

    "globulin": {
        "display_name": "Globulin",
        "unit": "g/dL",
        "default": (2.0, 3.5),
        "explanation": {
            "normal": "Globulin level is normal.",
            "low": "Low globulin may indicate immune deficiency.",
            "high": "High globulin may indicate infection or inflammatory disease."
        }
    },

    "ag_ratio": {
        "display_name": "A/G Ratio",
        "unit": "",
        "default": (1.0, 2.5),
        "explanation": {
            "normal": "Albumin to globulin ratio is normal.",
            "low": "Low A/G ratio may indicate liver or kidney disease.",
            "high": "High A/G ratio may indicate low globulin levels."
        }
    },

    "ggt": {
        "display_name": "GGT",
        "unit": "U/L",
        "default": (9, 48),
        "explanation": {
            "normal": "GGT level is normal.",
            "low": "Low GGT is generally not significant.",
            "high": "High GGT may indicate liver disease or alcohol abuse."
        }
    },

}


LFT_PATTERNS = {

    "sgot": [
        r"sgot[^0-9]*([0-9]+\.?[0-9]*)",
        r"ast[^0-9]*([0-9]+\.?[0-9]*)",
        r"aspartate[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.g\.o\.t[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "sgpt": [
        r"sgpt[^0-9]*([0-9]+\.?[0-9]*)",
        r"alt[^0-9]*([0-9]+\.?[0-9]*)",
        r"alanine[^0-9]*([0-9]+\.?[0-9]*)",
        r"s\.g\.p\.t[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "alp": [
        r"\balp\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"alkaline\s+phosphatase[^0-9]*([0-9]+\.?[0-9]*)",
        r"alk\s+phos[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "total_bilirubin": [
        r"total\s+bilirubin[^0-9]*([0-9]+\.?[0-9]*)",
        r"t\.?\s*bil[^0-9]*([0-9]+\.?[0-9]*)",
        r"bilirubin\s*,?\s*total[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "direct_bilirubin": [
        r"direct\s+bilirubin[^0-9]*([0-9]+\.?[0-9]*)",
        r"d\.?\s*bil[^0-9]*([0-9]+\.?[0-9]*)",
        r"bilirubin\s*,?\s*direct[^0-9]*([0-9]+\.?[0-9]*)",
        r"conjugated\s+bilirubin[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "indirect_bilirubin": [
        r"indirect\s+bilirubin[^0-9]*([0-9]+\.?[0-9]*)",
        r"i\.?\s*bil[^0-9]*([0-9]+\.?[0-9]*)",
        r"bilirubin\s*,?\s*indirect[^0-9]*([0-9]+\.?[0-9]*)",
        r"unconjugated\s+bilirubin[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "total_protein": [
        r"total\s+protein[^0-9]*([0-9]+\.?[0-9]*)",
        r"protein\s*,?\s*total[^0-9]*([0-9]+\.?[0-9]*)",
        r"\btp\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "albumin": [
        r"albumin[^0-9]*([0-9]+\.?[0-9]*)",
        r"\balb\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "globulin": [
        r"globulin[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bglob\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "ag_ratio": [
        r"a\s*/\s*g\s*ratio[^0-9]*([0-9]+\.?[0-9]*)",
        r"albumin\s*globulin\s*ratio[^0-9]*([0-9]+\.?[0-9]*)",
        r"a\/g[^0-9]*([0-9]+\.?[0-9]*)",
    ],

    "ggt": [
        r"\bggt\b[^0-9]*([0-9]+\.?[0-9]*)",
        r"gamma\s*gt[^0-9]*([0-9]+\.?[0-9]*)",
        r"gamma\s*glutamyl[^0-9]*([0-9]+\.?[0-9]*)",
        r"\bggtp\b[^0-9]*([0-9]+\.?[0-9]*)",
    ],

}


LFT_NLP_SYNONYMS = {
    "sgot":             ["sgot", "ast", "aspartate aminotransferase", "s.g.o.t"],
    "sgpt":             ["sgpt", "alt", "alanine aminotransferase", "s.g.p.t"],
    "alp":              ["alp", "alkaline phosphatase", "alk phos"],
    "total_bilirubin":  ["total bilirubin", "bilirubin total", "t.bil", "tbil"],
    "direct_bilirubin": ["direct bilirubin", "bilirubin direct", "conjugated bilirubin", "d.bil"],
    "indirect_bilirubin":["indirect bilirubin", "bilirubin indirect", "unconjugated bilirubin"],
    "total_protein":    ["total protein", "protein total", "tp"],
    "albumin":          ["albumin", "alb"],
    "globulin":         ["globulin", "glob"],
    "ag_ratio":         ["a/g ratio", "ag ratio", "albumin globulin ratio"],
    "ggt":              ["ggt", "gamma gt", "gamma glutamyl", "ggtp"],
}


def extract_lft_parameters(text):
    text_lower = text.lower()
    results = {}

    # Step 1 — Regex extraction
    for param_key, patterns in LFT_PATTERNS.items():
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

    # Step 2 — NLP extraction for missed parameters
    lines = text_lower.split("\n")
    for line in lines:
        line = line.strip()
        if not line:
            continue

        for param_key, synonyms in LFT_NLP_SYNONYMS.items():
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


def classify_lft_status(param_key, value):
    ref = LFT_REFERENCE_RANGES.get(param_key)
    if not ref:
        return "Unknown", None, None

    low, high = ref["default"]

    if value < low:
        return "Low", low, high
    elif value > high:
        return "High", low, high
    else:
        return "Normal", low, high


def analyze_lft(text):
    extracted = extract_lft_parameters(text)
    analysis_results = []

    for param_key, value in extracted.items():
        ref = LFT_REFERENCE_RANGES.get(param_key)
        if not ref:
            continue

        status, low, high = classify_lft_status(param_key, value)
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


def get_lft_summary(results):
    if not results:
        return "No LFT parameters could be extracted from the report."

    total = len(results)
    normal = sum(1 for r in results if r["status"] == "Normal")
    high = sum(1 for r in results if r["status"] == "High")
    low = sum(1 for r in results if r["status"] == "Low")

    summary = f"Analyzed {total} LFT parameters. "

    parts = []
    if normal:
        parts.append(f"{normal} are normal")
    if high:
        parts.append(f"{high} are high")
    if low:
        parts.append(f"{low} are low")

    summary += ", ".join(parts) + "."

    if high == 0 and low == 0:
        summary += " Your liver function report looks completely normal."
    elif high + low <= 2:
        summary += " Minor abnormalities found. Please consult your doctor."
    else:
        summary += " Multiple abnormalities found. Please consult a doctor immediately."

    return summary