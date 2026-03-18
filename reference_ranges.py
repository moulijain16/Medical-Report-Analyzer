CBC_REFERENCE_RANGES = {

    "hemoglobin": {
        "display_name": "Hemoglobin",
        "unit": "g/dL",
        "default": (13.0, 17.0),
        "explanation": {
            "normal": "Oxygen carrying capacity of blood is normal.",
            "low": "Low hemoglobin means possible anemia. Blood may not carry enough oxygen.",
            "high": "High hemoglobin may indicate dehydration or polycythemia."
        }
    },

    "wbc": {
        "display_name": "Total WBC Count",
        "unit": "cells/uL",
        "default": (4000, 11000),
        "explanation": {
            "normal": "White blood cell count is normal. Immune system is healthy.",
            "low": "Low WBC may indicate viral infection or weak immune system.",
            "high": "High WBC may indicate bacterial infection or inflammation."
        }
    },

    "neutrophils": {
        "display_name": "Neutrophils",
        "unit": "%",
        "default": (40.0, 75.0),
        "explanation": {
            "normal": "Neutrophil percentage is normal.",
            "low": "Low neutrophils may increase risk of infection.",
            "high": "High neutrophils may indicate bacterial infection."
        }
    },

    "lymphocytes": {
        "display_name": "Lymphocytes",
        "unit": "%",
        "default": (20.0, 45.0),
        "explanation": {
            "normal": "Lymphocyte count is normal.",
            "low": "Low lymphocytes may indicate immune suppression.",
            "high": "High lymphocytes may indicate viral infection."
        }
    },

    "eosinophils": {
        "display_name": "Eosinophils",
        "unit": "%",
        "default": (1.0, 6.0),
        "explanation": {
            "normal": "Eosinophil level is normal.",
            "low": "Low eosinophils are generally not significant.",
            "high": "High eosinophils may indicate allergy or parasitic infection."
        }
    },

    "monocytes": {
        "display_name": "Monocytes",
        "unit": "%",
        "default": (2.0, 10.0),
        "explanation": {
            "normal": "Monocyte level is normal.",
            "low": "Low monocytes are generally not significant.",
            "high": "High monocytes may indicate chronic infection."
        }
    },

    "basophils": {
        "display_name": "Basophils",
        "unit": "%",
        "default": (0.0, 1.0),
        "explanation": {
            "normal": "Basophil level is normal.",
            "low": "Low basophils are generally not significant.",
            "high": "High basophils may indicate allergic condition."
        }
    },

    "rbc": {
        "display_name": "RBC Count",
        "unit": "million/uL",
        "default": (4.5, 5.5),
        "explanation": {
            "normal": "Red blood cell count is normal.",
            "low": "Low RBC may indicate anemia or blood loss.",
            "high": "High RBC may indicate dehydration or polycythemia."
        }
    },

    "mcv": {
        "display_name": "MCV",
        "unit": "fL",
        "default": (80.0, 100.0),
        "explanation": {
            "normal": "Red blood cell size is normal.",
            "low": "Low MCV means red blood cells are smaller than normal. Possible iron deficiency.",
            "high": "High MCV means red blood cells are larger than normal. Possible B12 deficiency."
        }
    },

    "mch": {
        "display_name": "MCH",
        "unit": "pg",
        "default": (27.0, 33.0),
        "explanation": {
            "normal": "MCH is normal.",
            "low": "Low MCH suggests less hemoglobin per red blood cell.",
            "high": "High MCH suggests more hemoglobin per red blood cell."
        }
    },

    "mchc": {
        "display_name": "MCHC",
        "unit": "g/dL",
        "default": (31.5, 35.0),
        "explanation": {
            "normal": "Hemoglobin concentration in red blood cells is normal.",
            "low": "Low MCHC may indicate iron deficiency or thalassemia.",
            "high": "High MCHC may indicate hereditary spherocytosis."
        }
    },

    "hct": {
        "display_name": "HCT / PCV",
        "unit": "%",
        "default": (40.0, 50.0),
        "explanation": {
            "normal": "Hematocrit level is normal.",
            "low": "Low HCT may indicate anemia or blood loss.",
            "high": "High HCT may indicate dehydration."
        }
    },

    "rdw_cv": {
        "display_name": "RDW-CV",
        "unit": "%",
        "default": (11.5, 14.5),
        "explanation": {
            "normal": "Red blood cell size variation is normal.",
            "low": "Low RDW-CV is generally not significant.",
            "high": "High RDW-CV indicates variation in red blood cell size."
        }
    },

    "rdw_sd": {
        "display_name": "RDW-SD",
        "unit": "fL",
        "default": (35.0, 56.0),
        "explanation": {
            "normal": "Red blood cell width distribution is normal.",
            "low": "Low RDW-SD suggests uniform red blood cell size.",
            "high": "High RDW-SD indicates wide variation in red blood cell size."
        }
    },

    "platelets": {
        "display_name": "Platelet Count",
        "unit": "cells/uL",
        "default": (150000, 410000),
        "explanation": {
            "normal": "Platelet count is normal. Blood clotting is healthy.",
            "low": "Low platelets may increase bleeding risk.",
            "high": "High platelets may indicate infection or inflammation."
        }
    },

    "mpv": {
        "display_name": "MPV",
        "unit": "fL",
        "default": (7.5, 12.5),
        "explanation": {
            "normal": "Mean platelet volume is normal.",
            "low": "Low MPV may indicate bone marrow issues.",
            "high": "High MPV may indicate increased platelet activity."
        }
    },

    "pct": {
        "display_name": "PCT",
        "unit": "%",
        "default": (0.1, 0.5),
        "explanation": {
            "normal": "Plateletcrit is normal.",
            "low": "Low PCT may suggest low platelet mass.",
            "high": "High PCT may indicate thrombocytosis."
        }
    },

    "pdw": {
        "display_name": "PDW",
        "unit": "fL",
        "default": (10.0, 18.0),
        "explanation": {
            "normal": "Platelet distribution width is normal.",
            "low": "Low PDW is generally not significant.",
            "high": "High PDW indicates variation in platelet size."
        }
    },

    "abs_neutrophils": {
        "display_name": "Absolute Neutrophils",
        "unit": "cells/uL",
        "default": (1800, 7500),
        "explanation": {
            "normal": "Absolute neutrophil count is normal.",
            "low": "Low absolute neutrophils increases infection risk.",
            "high": "High absolute neutrophils may suggest bacterial infection."
        }
    },

    "abs_lymphocytes": {
        "display_name": "Absolute Lymphocytes",
        "unit": "cells/uL",
        "default": (1000, 4800),
        "explanation": {
            "normal": "Absolute lymphocyte count is normal.",
            "low": "Low absolute lymphocytes may indicate immune deficiency.",
            "high": "High absolute lymphocytes may indicate viral infection."
        }
    },

    "abs_eosinophils": {
        "display_name": "Absolute Eosinophils",
        "unit": "cells/uL",
        "default": (0, 500),
        "explanation": {
            "normal": "Absolute eosinophil count is normal.",
            "low": "Low eosinophils are generally not significant.",
            "high": "High eosinophils may suggest allergy or parasitic infection."
        }
    },

    "abs_monocytes": {
        "display_name": "Absolute Monocytes",
        "unit": "cells/uL",
        "default": (200, 950),
        "explanation": {
            "normal": "Absolute monocyte count is normal.",
            "low": "Low monocytes are generally not significant.",
            "high": "High monocytes may indicate chronic infection."
        }
    }

}