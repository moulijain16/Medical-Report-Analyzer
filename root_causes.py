ROOT_CAUSES = {

    # ══ CBC ══

    "hemoglobin": {
        "high": [
            "Dehydration or low water intake",
            "Smoking or living at high altitude",
            "Polycythemia vera (bone marrow disorder)",
            "Excess iron intake",
        ],
        "low": [
            "Iron deficiency in diet",
            "Vitamin B12 or folate deficiency",
            "Heavy blood loss or menstruation",
            "Chronic kidney disease",
            "Poor nutrition or malnutrition",
        ]
    },

    "wbc": {
        "high": [
            "Bacterial infection in body",
            "Inflammation or injury",
            "Stress or heavy exercise",
            "Leukemia or bone marrow disorder",
            "Use of certain medications like steroids",
        ],
        "low": [
            "Viral infection like HIV or hepatitis",
            "Bone marrow damage",
            "Autoimmune disease",
            "Chemotherapy or radiation therapy",
            "Severe nutritional deficiency",
        ]
    },

    "neutrophils": {
        "high": [
            "Bacterial infection",
            "Physical or emotional stress",
            "Inflammation or injury",
            "Steroid medication use",
        ],
        "low": [
            "Viral infection",
            "Chemotherapy side effects",
            "Autoimmune disorder",
            "Bone marrow problems",
        ]
    },

    "lymphocytes": {
        "high": [
            "Viral infection like cold or flu",
            "Tuberculosis (TB)",
            "Lymphocytic leukemia",
            "Chronic infection",
        ],
        "low": [
            "HIV or AIDS",
            "Steroid use",
            "Chemotherapy",
            "Severe stress or malnutrition",
        ]
    },

    "eosinophils": {
        "high": [
            "Allergic reaction or asthma",
            "Parasitic infection",
            "Skin conditions like eczema",
            "Certain medications",
        ],
        "low": [
            "Steroid medication use",
            "Acute bacterial infection",
            "High stress levels",
        ]
    },

    "monocytes": {
        "high": [
            "Chronic infection like TB",
            "Autoimmune disease",
            "Inflammatory bowel disease",
            "Viral infection",
        ],
        "low": [
            "Bone marrow suppression",
            "Chemotherapy",
            "Steroid use",
        ]
    },

    "basophils": {
        "high": [
            "Allergic reaction",
            "Hypothyroidism",
            "Chronic inflammation",
            "Myeloproliferative disorder",
        ],
        "low": [
            "Steroid use",
            "Acute allergic reaction",
            "Hyperthyroidism",
        ]
    },

    "rbc": {
        "high": [
            "Dehydration",
            "Smoking",
            "Living at high altitude",
            "Polycythemia vera",
        ],
        "low": [
            "Iron deficiency",
            "Vitamin B12 deficiency",
            "Blood loss",
            "Chronic kidney disease",
            "Poor diet and nutrition",
        ]
    },

    "mcv": {
        "high": [
            "Vitamin B12 deficiency",
            "Folic acid deficiency",
            "Alcohol abuse",
            "Liver disease",
            "Hypothyroidism",
        ],
        "low": [
            "Iron deficiency anemia",
            "Thalassemia",
            "Chronic disease",
            "Lead poisoning",
        ]
    },

    "mch": {
        "high": [
            "Vitamin B12 deficiency",
            "Folic acid deficiency",
            "Liver disease",
        ],
        "low": [
            "Iron deficiency",
            "Thalassemia",
            "Chronic inflammation",
        ]
    },

    "mchc": {
        "high": [
            "Hereditary spherocytosis",
            "Severe dehydration",
            "Auto immune hemolytic anemia",
        ],
        "low": [
            "Iron deficiency anemia",
            "Thalassemia",
            "Vitamin B6 deficiency",
        ]
    },

    "hct": {
        "high": [
            "Dehydration",
            "Polycythemia vera",
            "Smoking",
            "Living at high altitude",
        ],
        "low": [
            "Anemia",
            "Blood loss",
            "Poor nutrition",
            "Chronic kidney disease",
        ]
    },

    "platelets": {
        "high": [
            "Infection or inflammation",
            "Iron deficiency",
            "After surgery or injury",
            "Bone marrow disorder",
        ],
        "low": [
            "Viral infection like dengue",
            "Autoimmune disease",
            "Chemotherapy",
            "Alcohol abuse",
            "Liver disease",
        ]
    },

    "rdw_cv": {
        "high": [
            "Iron deficiency anemia",
            "Vitamin B12 deficiency",
            "Mixed nutritional deficiency",
            "Liver disease",
        ],
        "low": [
            "Generally not significant",
        ]
    },

    "mpv": {
        "high": [
            "Increased platelet destruction",
            "Diabetes",
            "Heart disease risk",
            "Inflammatory condition",
        ],
        "low": [
            "Bone marrow suppression",
            "Chemotherapy",
            "Aplastic anemia",
        ]
    },

    # ══ LFT ══

    "sgot": {
        "high": [
            "Liver damage or hepatitis",
            "Heart attack or heart disease",
            "Heavy alcohol consumption",
            "Fatty liver disease",
            "Certain medications like painkillers",
        ],
        "low": [
            "Vitamin B6 deficiency",
            "Generally not significant",
        ]
    },

    "sgpt": {
        "high": [
            "Liver inflammation or hepatitis",
            "Fatty liver disease",
            "Heavy alcohol consumption",
            "Obesity",
            "Certain medications",
            "Diabetes",
        ],
        "low": [
            "Generally not significant",
            "Vitamin B6 deficiency",
        ]
    },

    "alp": {
        "high": [
            "Liver or bile duct disease",
            "Bone disorders",
            "Pregnancy",
            "Hyperparathyroidism",
            "Certain medications",
        ],
        "low": [
            "Malnutrition or zinc deficiency",
            "Hypothyroidism",
            "Pernicious anemia",
        ]
    },

    "total_bilirubin": {
        "high": [
            "Liver disease or hepatitis",
            "Bile duct blockage",
            "Hemolytic anemia",
            "Jaundice",
            "Fasting for long periods",
        ],
        "low": [
            "Generally not significant",
        ]
    },

    "direct_bilirubin": {
        "high": [
            "Bile duct blockage",
            "Liver disease",
            "Hepatitis",
            "Gallstones",
        ],
        "low": [
            "Generally not significant",
        ]
    },

    "indirect_bilirubin": {
        "high": [
            "Hemolytic anemia",
            "Blood transfusion reaction",
            "Newborn jaundice",
            "Sickle cell disease",
        ],
        "low": [
            "Generally not significant",
        ]
    },

    "albumin": {
        "high": [
            "Dehydration",
            "High protein diet",
        ],
        "low": [
            "Liver disease or cirrhosis",
            "Malnutrition or poor diet",
            "Kidney disease",
            "Chronic inflammation",
            "Burns or major surgery",
        ]
    },

    "total_protein": {
        "high": [
            "Dehydration",
            "Chronic inflammation",
            "Multiple myeloma",
        ],
        "low": [
            "Malnutrition",
            "Liver disease",
            "Kidney disease",
            "Inflammatory bowel disease",
        ]
    },

    "globulin": {
        "high": [
            "Chronic infection like TB",
            "Autoimmune disease",
            "Liver disease",
            "Multiple myeloma",
        ],
        "low": [
            "Immune deficiency",
            "Malnutrition",
            "Kidney disease",
        ]
    },

    "ggt": {
        "high": [
            "Heavy alcohol consumption",
            "Liver disease or hepatitis",
            "Bile duct disease",
            "Certain medications",
            "Obesity or diabetes",
        ],
        "low": [
            "Generally not significant",
        ]
    },

    # ══ KFT ══

    "creatinine": {
        "high": [
            "Kidney damage or disease",
            "Dehydration",
            "High protein diet",
            "Intense exercise",
            "Certain medications",
        ],
        "low": [
            "Low muscle mass",
            "Malnutrition",
            "Liver disease",
            "Pregnancy",
        ]
    },

    "urea": {
        "high": [
            "Kidney disease",
            "Dehydration",
            "High protein diet",
            "Heart failure",
            "Bleeding in digestive tract",
        ],
        "low": [
            "Liver disease",
            "Malnutrition or low protein diet",
            "Overhydration",
        ]
    },

    "bun": {
        "high": [
            "Kidney disease",
            "Dehydration",
            "High protein diet",
            "Heart failure",
        ],
        "low": [
            "Liver disease",
            "Low protein diet",
            "Overhydration",
        ]
    },

    "uric_acid": {
        "high": [
            "Gout or joint disease",
            "Kidney disease",
            "High purine diet — red meat, seafood",
            "Alcohol consumption",
            "Obesity",
            "Dehydration",
        ],
        "low": [
            "Low purine diet",
            "Certain medications",
            "Wilson disease",
        ]
    },

    "sodium": {
        "high": [
            "Dehydration",
            "High salt diet",
            "Diabetes insipidus",
            "Kidney disease",
        ],
        "low": [
            "Excessive water intake",
            "Vomiting or diarrhea",
            "Heart or kidney failure",
            "Certain medications like diuretics",
        ]
    },

    "potassium": {
        "high": [
            "Kidney disease",
            "Excessive potassium supplements",
            "Certain medications",
            "Dehydration",
        ],
        "low": [
            "Vomiting or diarrhea",
            "Diuretic medication use",
            "Low potassium diet",
            "Excessive sweating",
        ]
    },

    "calcium": {
        "high": [
            "Hyperparathyroidism",
            "Excessive vitamin D intake",
            "Cancer",
            "Dehydration",
        ],
        "low": [
            "Vitamin D deficiency",
            "Hypoparathyroidism",
            "Kidney disease",
            "Low calcium diet",
            "Magnesium deficiency",
        ]
    },

    "egfr": {
        "high": [
            "Generally not significant",
        ],
        "low": [
            "Chronic kidney disease",
            "Diabetes",
            "High blood pressure",
            "Repeated kidney infections",
            "Long term use of painkillers",
        ]
    },

    # ══ SUGAR ══

    "fasting_glucose": {
        "high": [
            "Type 2 diabetes",
            "Prediabetes",
            "High carbohydrate diet",
            "Lack of physical activity",
            "Obesity",
            "Family history of diabetes",
            "High stress levels",
        ],
        "low": [
            "Skipping meals",
            "Excess insulin or diabetes medication",
            "Alcohol consumption",
            "Extreme exercise without eating",
        ]
    },

    "pp_glucose": {
        "high": [
            "Diabetes or prediabetes",
            "Eating too many carbohydrates",
            "Lack of exercise after meals",
            "Insulin resistance",
        ],
        "low": [
            "Excess insulin",
            "Skipping meals",
            "Heavy exercise",
        ]
    },

    "hba1c": {
        "high": [
            "Uncontrolled diabetes for 3 months",
            "High sugar diet consistently",
            "No regular exercise",
            "Obesity",
            "Not taking diabetes medications properly",
        ],
        "low": [
            "Excess insulin medication",
            "Hemolytic anemia",
            "Blood transfusion",
        ]
    },

    "random_glucose": {
        "high": [
            "Diabetes",
            "Recent high sugar meal",
            "Stress or illness",
            "Steroid medications",
        ],
        "low": [
            "Excess insulin",
            "Long gap between meals",
            "Heavy exercise",
        ]
    },

    "insulin": {
        "high": [
            "Insulin resistance",
            "Type 2 diabetes",
            "Obesity",
            "Polycystic ovary syndrome (PCOS)",
            "High carbohydrate diet",
        ],
        "low": [
            "Type 1 diabetes",
            "Pancreatic damage",
            "Low carbohydrate diet",
        ]
    },

    # ══ LIPID ══

    "total_cholesterol": {
        "high": [
            "High fat and fried food diet",
            "Lack of exercise",
            "Obesity",
            "Smoking",
            "Family history of high cholesterol",
            "Hypothyroidism",
            "Diabetes",
        ],
        "low": [
            "Malnutrition",
            "Hyperthyroidism",
            "Liver disease",
            "Certain medications",
        ]
    },

    "triglycerides": {
        "high": [
            "High sugar and carbohydrate diet",
            "Alcohol consumption",
            "Obesity",
            "Diabetes",
            "Lack of exercise",
            "Hypothyroidism",
        ],
        "low": [
            "Low fat diet",
            "Malnutrition",
            "Hyperthyroidism",
        ]
    },

    "hdl": {
        "high": [
            "Regular exercise",
            "Healthy diet with good fats",
            "Moderate alcohol consumption",
        ],
        "low": [
            "Lack of exercise",
            "Smoking",
            "Obesity",
            "High carbohydrate diet",
            "Type 2 diabetes",
        ]
    },

    "ldl": {
        "high": [
            "High saturated fat diet",
            "Lack of exercise",
            "Obesity",
            "Smoking",
            "Family history",
            "Hypothyroidism",
            "Diabetes",
        ],
        "low": [
            "Low fat diet",
            "Malnutrition",
            "Hyperthyroidism",
            "Statin medications",
        ]
    },

    "vldl": {
        "high": [
            "High triglycerides",
            "Obesity",
            "Diabetes",
            "Alcohol consumption",
            "High carbohydrate diet",
        ],
        "low": [
            "Low fat diet",
            "Malnutrition",
        ]
    },

    # ══ THYROID ══

    "tsh": {
        "high": [
            "Hypothyroidism — underactive thyroid",
            "Hashimoto thyroiditis",
            "Iodine deficiency",
            "Certain medications",
            "Pituitary gland disorder",
        ],
        "low": [
            "Hyperthyroidism — overactive thyroid",
            "Graves disease",
            "Excess thyroid medication",
            "Pituitary gland problem",
        ]
    },

    "t3": {
        "high": [
            "Hyperthyroidism",
            "Graves disease",
            "Thyroid nodules",
            "Excess iodine intake",
        ],
        "low": [
            "Hypothyroidism",
            "Malnutrition",
            "Chronic illness",
            "Iodine deficiency",
        ]
    },

    "t4": {
        "high": [
            "Hyperthyroidism",
            "Graves disease",
            "Excess thyroid hormone medication",
            "Thyroiditis",
        ],
        "low": [
            "Hypothyroidism",
            "Iodine deficiency",
            "Hashimoto thyroiditis",
            "Pituitary gland disorder",
        ]
    },

    "free_t3": {
        "high": [
            "Hyperthyroidism",
            "Graves disease",
            "Thyroid nodules",
        ],
        "low": [
            "Hypothyroidism",
            "Severe illness",
            "Malnutrition",
        ]
    },

    "free_t4": {
        "high": [
            "Hyperthyroidism",
            "Thyroiditis",
            "Excess thyroid medication",
        ],
        "low": [
            "Hypothyroidism",
            "Pituitary gland disorder",
            "Iodine deficiency",
        ]
    },

}


def get_root_causes(param_key, status):
    """Get root causes for a parameter based on its status."""
    if status == "Normal":
        return []

    param_data = ROOT_CAUSES.get(param_key, {})
    causes = param_data.get(status.lower(), [])
    return causes