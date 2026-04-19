DRUG_DATABASE = {
    "Warfarin": {
        "generic_name": "Warfarin",
        "brand_names": ["Coumadin", "Jantoven"],
        "class": "Anticoagulant",
        "aliases": ["Coumadin", "blood thinner"],
        "mechanism": "Vitamin K antagonist - inhibits clotting factors II, VII, IX, X",
        "description": "Blood thinner used to prevent blood clots, stroke, and heart attack.",
        "uses": ["Atrial fibrillation", "Deep vein thrombosis", "Pulmonary embolism", "Stroke prevention"],
        "side_effects": [
            {"effect": "Bleeding", "severity": "major", "frequency": "common"},
            {"effect": "Bruising easily", "severity": "moderate", "frequency": "common"},
            {"effect": "Nausea", "severity": "minor", "frequency": "uncommon"},
            {"effect": "Hair loss", "severity": "minor", "frequency": "rare"},
            {"effect": "Purple toe syndrome", "severity": "moderate", "frequency": "rare"}
        ],
        "contraindications": ["Active bleeding", "Pregnancy (1st & 3rd trimester)", "Severe liver disease"],
        "monitoring": ["INR/PT levels", "Signs of bleeding"],
        "half_life": "20-60 hours",
        "metabolism": "Hepatic (CYP2C9)"
    },
    "Aspirin": {
        "generic_name": "Aspirin",
        "brand_names": ["Bayer", "Ecotrin", "Bufferin"],
        "class": "NSAID",
        "aliases": ["ASA", "acetylsalicylic acid"],
        "mechanism": "Irreversible COX-1/COX-2 inhibitor, antiplatelet aggregation",
        "description": "NSAID used for pain, fever, inflammation, and cardiovascular protection.",
        "uses": ["Pain relief", "Fever reduction", "Anti-inflammatory", "Heart attack prevention", "Stroke prevention"],
        "side_effects": [
            {"effect": "GI bleeding", "severity": "major", "frequency": "uncommon"},
            {"effect": "Stomach ulcers", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Tinnitus (ringing in ears)", "severity": "moderate", "frequency": "dose-related"},
            {"effect": "Nausea", "severity": "minor", "frequency": "common"},
            {"effect": "Allergic reaction", "severity": "major", "frequency": "rare"},
            {"effect": "Reye's syndrome (children)", "severity": "major", "frequency": "rare"}
        ],
        "contraindications": ["Children with viral illness", "Active GI bleeding", "Aspirin allergy"],
        "monitoring": ["Signs of GI bleeding", "Renal function"],
        "half_life": "15-20 minutes (ASA), 3-5 hours (salicylate)",
        "metabolism": "Hepatic hydrolysis"
    },
    "Ibuprofen": {
        "generic_name": "Ibuprofen",
        "brand_names": ["Advil", "Motrin", "Nurofen"],
        "class": "NSAID",
        "aliases": ["Advil", "Motrin"],
        "mechanism": "Reversible COX-1/COX-2 inhibitor",
        "description": "Anti-inflammatory drug for pain, fever, and inflammation.",
        "uses": ["Pain relief", "Fever", "Arthritis", "Menstrual cramps", "Headache"],
        "side_effects": [
            {"effect": "Stomach pain", "severity": "moderate", "frequency": "common"},
            {"effect": "GI bleeding", "severity": "major", "frequency": "uncommon"},
            {"effect": "Kidney damage", "severity": "major", "frequency": "rare"},
            {"effect": "High blood pressure", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Headache", "severity": "minor", "frequency": "common"},
            {"effect": "Cardiovascular events", "severity": "major", "frequency": "rare"}
        ],
        "contraindications": ["Renal impairment", "Active peptic ulcer", "3rd trimester pregnancy"],
        "monitoring": ["Renal function", "Blood pressure", "GI symptoms"],
        "half_life": "2 hours",
        "metabolism": "Hepatic (CYP2C9)"
    },
    "Metformin": {
        "generic_name": "Metformin",
        "brand_names": ["Glucophage", "Glumetza", "Fortamet"],
        "class": "Antidiabetic",
        "aliases": ["Glucophage"],
        "mechanism": "AMPK activator - decreases hepatic glucose production, improves insulin sensitivity",
        "description": "First-line medication for type 2 diabetes.",
        "uses": ["Type 2 diabetes", "PCOS", "Prediabetes prevention"],
        "side_effects": [
            {"effect": "Nausea", "severity": "minor", "frequency": "very common"},
            {"effect": "Diarrhea", "severity": "minor", "frequency": "very common"},
            {"effect": "Stomach upset", "severity": "minor", "frequency": "common"},
            {"effect": "Lactic acidosis", "severity": "major", "frequency": "very rare"},
            {"effect": "B12 deficiency", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Metallic taste", "severity": "minor", "frequency": "common"}
        ],
        "contraindications": ["eGFR < 30", "Acute kidney injury", "Iodinated contrast (temporarily)"],
        "monitoring": ["Renal function", "B12 levels", "Blood glucose"],
        "half_life": "4-8 hours",
        "metabolism": "Not metabolized, renally excreted"
    },
    "Lisinopril": {
        "generic_name": "Lisinopril",
        "brand_names": ["Zestril", "Prinivil", "Qbrelis"],
        "class": "Antihypertensive",
        "aliases": ["Zestril", "ACE inhibitor"],
        "mechanism": "ACE inhibitor - blocks conversion of angiotensin I to angiotensin II",
        "description": "ACE inhibitor for hypertension, heart failure, and kidney protection in diabetes.",
        "uses": ["Hypertension", "Heart failure", "Post-MI", "Diabetic nephropathy"],
        "side_effects": [
            {"effect": "Dry cough", "severity": "moderate", "frequency": "very common (10-15%)"},
            {"effect": "Dizziness", "severity": "minor", "frequency": "common"},
            {"effect": "Hyperkalemia", "severity": "major", "frequency": "uncommon"},
            {"effect": "Angioedema", "severity": "major", "frequency": "rare but serious"},
            {"effect": "Hypotension", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Renal impairment", "severity": "moderate", "frequency": "uncommon"}
        ],
        "contraindications": ["Pregnancy", "History of angioedema", "Bilateral renal artery stenosis"],
        "monitoring": ["Blood pressure", "Renal function", "Potassium levels"],
        "half_life": "12 hours",
        "metabolism": "Not metabolized, renally excreted"
    },
    "Atorvastatin": {
        "generic_name": "Atorvastatin",
        "brand_names": ["Lipitor"],
        "class": "Statin",
        "aliases": ["Lipitor"],
        "mechanism": "HMG-CoA reductase inhibitor - reduces cholesterol synthesis",
        "description": "Statin medication to lower cholesterol and reduce cardiovascular risk.",
        "uses": ["High cholesterol", "Cardiovascular disease prevention", "Stroke prevention"],
        "side_effects": [
            {"effect": "Muscle pain (myalgia)", "severity": "moderate", "frequency": "common"},
            {"effect": "Rhabdomyolysis", "severity": "major", "frequency": "very rare"},
            {"effect": "Liver enzyme elevation", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Headache", "severity": "minor", "frequency": "common"},
            {"effect": "Digestive issues", "severity": "minor", "frequency": "common"},
            {"effect": "Diabetes risk increase", "severity": "moderate", "frequency": "uncommon"}
        ],
        "contraindications": ["Active liver disease", "Pregnancy", "Breastfeeding"],
        "monitoring": ["Liver function tests", "CK levels if muscle symptoms", "Blood glucose"],
        "half_life": "14 hours",
        "metabolism": "Hepatic (CYP3A4)"
    },
    "Amoxicillin": {
        "generic_name": "Amoxicillin",
        "brand_names": ["Amoxil", "Trimox"],
        "class": "Antibiotic",
        "aliases": ["Amoxil"],
        "mechanism": "Beta-lactam - inhibits bacterial cell wall synthesis",
        "description": "Broad-spectrum penicillin antibiotic for bacterial infections.",
        "uses": ["Respiratory infections", "Ear infections", "UTI", "Skin infections", "H. pylori"],
        "side_effects": [
            {"effect": "Diarrhea", "severity": "minor", "frequency": "common"},
            {"effect": "Nausea", "severity": "minor", "frequency": "common"},
            {"effect": "Skin rash", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Allergic reaction/anaphylaxis", "severity": "major", "frequency": "rare"},
            {"effect": "C. difficile colitis", "severity": "major", "frequency": "rare"},
            {"effect": "Oral thrush", "severity": "minor", "frequency": "uncommon"}
        ],
        "contraindications": ["Penicillin allergy"],
        "monitoring": ["Signs of allergic reaction", "Renal function (severe impairment)"],
        "half_life": "1-1.5 hours",
        "metabolism": "Minimal hepatic, primarily renal excretion"
    },
    "Omeprazole": {
        "generic_name": "Omeprazole",
        "brand_names": ["Prilosec", "Losec"],
        "class": "PPI",
        "aliases": ["Prilosec", "proton pump inhibitor"],
        "mechanism": "Proton pump inhibitor - irreversibly inhibits H+/K+ ATPase",
        "description": "Reduces stomach acid for GERD, ulcers, and H. pylori treatment.",
        "uses": ["GERD", "Peptic ulcer", "H. pylori (combination)", "Zollinger-Ellison syndrome"],
        "side_effects": [
            {"effect": "Headache", "severity": "minor", "frequency": "common"},
            {"effect": "Diarrhea", "severity": "minor", "frequency": "common"},
            {"effect": "B12 deficiency (long-term)", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Magnesium deficiency", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "C. difficile risk", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Bone fracture risk", "severity": "moderate", "frequency": "rare (long-term)"}
        ],
        "contraindications": ["Known hypersensitivity"],
        "monitoring": ["B12 levels (long-term)", "Magnesium levels", "Bone density (long-term)"],
        "half_life": "0.5-1 hour",
        "metabolism": "Hepatic (CYP2C19, CYP3A4)"
    },
    "Sertraline": {
        "generic_name": "Sertraline",
        "brand_names": ["Zoloft"],
        "class": "Antidepressant",
        "aliases": ["Zoloft", "SSRI"],
        "mechanism": "Selective serotonin reuptake inhibitor (SSRI)",
        "description": "SSRI antidepressant for depression, anxiety, OCD, and PTSD.",
        "uses": ["Depression", "Anxiety disorders", "OCD", "PTSD", "Panic disorder", "PMDD"],
        "side_effects": [
            {"effect": "Nausea", "severity": "minor", "frequency": "very common"},
            {"effect": "Sexual dysfunction", "severity": "moderate", "frequency": "common"},
            {"effect": "Insomnia", "severity": "minor", "frequency": "common"},
            {"effect": "Diarrhea", "severity": "minor", "frequency": "common"},
            {"effect": "Serotonin syndrome", "severity": "major", "frequency": "rare"},
            {"effect": "Suicidal thoughts (initial)", "severity": "major", "frequency": "rare (esp. <25 yrs)"},
            {"effect": "Weight changes", "severity": "minor", "frequency": "uncommon"}
        ],
        "contraindications": ["MAOIs (within 14 days)", "Pimozide use"],
        "monitoring": ["Mood changes", "Suicidal ideation", "Serotonin syndrome symptoms"],
        "half_life": "24 hours",
        "metabolism": "Hepatic (CYP2C19, CYP2D6)"
    },
    "Tramadol": {
        "generic_name": "Tramadol",
        "brand_names": ["Ultram", "ConZip"],
        "class": "Opioid",
        "aliases": ["Ultram"],
        "mechanism": "Weak opioid agonist + serotonin/norepinephrine reuptake inhibitor",
        "description": "Opioid analgesic for moderate to moderately severe pain.",
        "uses": ["Moderate pain", "Chronic pain", "Post-operative pain"],
        "side_effects": [
            {"effect": "Nausea", "severity": "moderate", "frequency": "very common"},
            {"effect": "Dizziness", "severity": "moderate", "frequency": "common"},
            {"effect": "Constipation", "severity": "minor", "frequency": "common"},
            {"effect": "Seizures", "severity": "major", "frequency": "rare"},
            {"effect": "Serotonin syndrome", "severity": "major", "frequency": "rare"},
            {"effect": "Respiratory depression", "severity": "major", "frequency": "rare"},
            {"effect": "Dependence", "severity": "major", "frequency": "with prolonged use"}
        ],
        "contraindications": ["MAOIs", "Severe respiratory depression", "Acute intoxication"],
        "monitoring": ["Seizure risk", "Respiratory status", "Signs of serotonin syndrome"],
        "half_life": "5-6 hours",
        "metabolism": "Hepatic (CYP2D6, CYP3A4)"
    },
    "Diazepam": {
        "generic_name": "Diazepam",
        "brand_names": ["Valium"],
        "class": "Benzodiazepine",
        "aliases": ["Valium"],
        "mechanism": "GABA-A receptor positive allosteric modulator",
        "description": "Benzodiazepine for anxiety, seizures, muscle spasms, and alcohol withdrawal.",
        "uses": ["Anxiety", "Seizures", "Muscle spasms", "Alcohol withdrawal", "Procedural sedation"],
        "side_effects": [
            {"effect": "Sedation/drowsiness", "severity": "moderate", "frequency": "very common"},
            {"effect": "Dependence", "severity": "major", "frequency": "with prolonged use"},
            {"effect": "Memory impairment", "severity": "moderate", "frequency": "common"},
            {"effect": "Respiratory depression", "severity": "major", "frequency": "overdose risk"},
            {"effect": "Falls risk", "severity": "moderate", "frequency": "common (elderly)"},
            {"effect": "Paradoxical agitation", "severity": "moderate", "frequency": "rare"}
        ],
        "contraindications": ["Sleep apnea", "Myasthenia gravis", "Acute narrow-angle glaucoma"],
        "monitoring": ["Respiratory function", "Level of consciousness", "Fall risk"],
        "half_life": "20-100 hours (active metabolites)",
        "metabolism": "Hepatic (CYP2C19, CYP3A4)"
    },
    "Metoprolol": {
        "generic_name": "Metoprolol",
        "brand_names": ["Lopressor", "Toprol XL"],
        "class": "Antihypertensive",
        "aliases": ["Lopressor", "beta blocker"],
        "mechanism": "Selective beta-1 adrenergic receptor blocker",
        "description": "Beta-blocker for hypertension, heart failure, and angina.",
        "uses": ["Hypertension", "Heart failure", "Angina", "Post-MI", "Arrhythmia"],
        "side_effects": [
            {"effect": "Fatigue", "severity": "minor", "frequency": "common"},
            {"effect": "Bradycardia", "severity": "moderate", "frequency": "common"},
            {"effect": "Dizziness", "severity": "minor", "frequency": "common"},
            {"effect": "Depression", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Bronchospasm", "severity": "major", "frequency": "rare (at higher doses)"},
            {"effect": "Cold extremities", "severity": "minor", "frequency": "common"}
        ],
        "contraindications": ["Severe bradycardia", "Heart block", "Cardiogenic shock", "Decompensated HF"],
        "monitoring": ["Heart rate", "Blood pressure", "Signs of heart failure"],
        "half_life": "3-7 hours",
        "metabolism": "Hepatic (CYP2D6)"
    },
    "Clopidogrel": {
        "generic_name": "Clopidogrel",
        "brand_names": ["Plavix"],
        "class": "Anticoagulant",
        "aliases": ["Plavix", "antiplatelet"],
        "mechanism": "Irreversible P2Y12 ADP receptor antagonist - inhibits platelet aggregation",
        "description": "Antiplatelet agent to prevent heart attacks and strokes.",
        "uses": ["Acute coronary syndrome", "Stroke prevention", "Peripheral artery disease", "Coronary stent"],
        "side_effects": [
            {"effect": "Bleeding", "severity": "major", "frequency": "common"},
            {"effect": "Bruising", "severity": "minor", "frequency": "common"},
            {"effect": "GI upset", "severity": "minor", "frequency": "uncommon"},
            {"effect": "TTP (rare)", "severity": "major", "frequency": "very rare"},
            {"effect": "Rash", "severity": "minor", "frequency": "rare"}
        ],
        "contraindications": ["Active pathological bleeding", "Hypersensitivity"],
        "monitoring": ["Signs of bleeding", "CBC", "Renal function"],
        "half_life": "7-8 hours (active metabolite: 30 min)",
        "metabolism": "Hepatic (CYP2C19) - prodrug"
    },
    "Ciprofloxacin": {
        "generic_name": "Ciprofloxacin",
        "brand_names": ["Cipro"],
        "class": "Antibiotic",
        "aliases": ["Cipro", "fluoroquinolone"],
        "mechanism": "DNA gyrase/topoisomerase IV inhibitor",
        "description": "Fluoroquinolone antibiotic for UTIs, respiratory infections, and more.",
        "uses": ["UTI", "Respiratory infections", "GI infections", "Skin infections", "Anthrax"],
        "side_effects": [
            {"effect": "Nausea", "severity": "minor", "frequency": "common"},
            {"effect": "Diarrhea", "severity": "minor", "frequency": "common"},
            {"effect": "Tendon rupture", "severity": "major", "frequency": "rare"},
            {"effect": "QT prolongation", "severity": "major", "frequency": "uncommon"},
            {"effect": "C. difficile", "severity": "major", "frequency": "uncommon"},
            {"effect": "Peripheral neuropathy", "severity": "major", "frequency": "rare"},
            {"effect": "CNS effects (confusion)", "severity": "moderate", "frequency": "uncommon"}
        ],
        "contraindications": ["Tendon disorders history", "QT prolongation", "Myasthenia gravis"],
        "monitoring": ["ECG (QT interval)", "Tendon pain", "CNS symptoms"],
        "half_life": "4 hours",
        "metabolism": "Hepatic (minimal), renal excretion"
    },
    "Simvastatin": {
        "generic_name": "Simvastatin",
        "brand_names": ["Zocor"],
        "class": "Statin",
        "aliases": ["Zocor"],
        "mechanism": "HMG-CoA reductase inhibitor",
        "description": "Statin for lowering LDL cholesterol and cardiovascular risk reduction.",
        "uses": ["High cholesterol", "Cardiovascular prevention"],
        "side_effects": [
            {"effect": "Muscle pain/weakness", "severity": "moderate", "frequency": "common"},
            {"effect": "Rhabdomyolysis", "severity": "major", "frequency": "rare"},
            {"effect": "Liver enzyme elevation", "severity": "moderate", "frequency": "uncommon"},
            {"effect": "Headache", "severity": "minor", "frequency": "common"},
            {"effect": "Diabetes risk", "severity": "moderate", "frequency": "uncommon"}
        ],
        "contraindications": ["Active liver disease", "Pregnancy", "Strong CYP3A4 inhibitors"],
        "monitoring": ["CK levels", "Liver function", "Blood glucose"],
        "half_life": "3 hours",
        "metabolism": "Hepatic (CYP3A4)"
    },
    "Amlodipine": {
        "generic_name": "Amlodipine",
        "brand_names": ["Norvasc"],
        "class": "Antihypertensive",
        "aliases": ["Norvasc", "calcium channel blocker"],
        "mechanism": "Calcium channel blocker (dihydropyridine type)",
        "description": "Calcium channel blocker for hypertension and angina.",
        "uses": ["Hypertension", "Angina", "Coronary artery disease"],
        "side_effects": [
            {"effect": "Peripheral edema (ankle swelling)", "severity": "moderate", "frequency": "very common"},
            {"effect": "Headache", "severity": "minor", "frequency": "common"},
            {"effect": "Flushing", "severity": "minor", "frequency": "common"},
            {"effect": "Dizziness", "severity": "minor", "frequency": "common"},
            {"effect": "Palpitations", "severity": "minor", "frequency": "uncommon"},
            {"effect": "Gingival hyperplasia", "severity": "minor", "frequency": "rare"}
        ],
        "contraindications": ["Cardiogenic shock", "Severe aortic stenosis"],
        "monitoring": ["Blood pressure", "Heart rate", "Signs of edema"],
        "half_life": "30-50 hours",
        "metabolism": "Hepatic (CYP3A4)"
    },
    "Paracetamol": {
        "generic_name": "Paracetamol (Acetaminophen)",
        "brand_names": ["Tylenol", "Calpol", "Dolo"],
        "class": "Analgesic",
        "aliases": ["Acetaminophen", "Tylenol", "Calpol", "Dolo 650"],
        "mechanism": "COX inhibitor in CNS, not significant peripherally",
        "description": "Common analgesic and antipyretic for pain and fever.",
        "uses": ["Pain relief", "Fever", "Headache", "Arthritis (mild)"],
        "side_effects": [
            {"effect": "Liver damage (overdose)", "severity": "major", "frequency": "dose-dependent"},
            {"effect": "Skin reactions (rare)", "severity": "moderate", "frequency": "rare"},
            {"effect": "Kidney damage (long-term high dose)", "severity": "moderate", "frequency": "rare"},
            {"effect": "Nausea (at high doses)", "severity": "minor", "frequency": "uncommon"}
        ],
        "contraindications": ["Severe liver disease", "Alcoholism"],
        "monitoring": ["Liver function (chronic use/high dose)"],
        "half_life": "1-4 hours",
        "metabolism": "Hepatic (glucuronidation, sulfation, CYP2E1 at high doses)"
    }
}

INTERACTION_DATABASE = [
    {
        "drug1": "Warfarin",
        "drug2": "Aspirin",
        "severity": "major",
        "mechanism": "Additive anticoagulant/antiplatelet effect + GI mucosal damage by aspirin",
        "description": "Concurrent use significantly increases bleeding risk. Aspirin inhibits platelet function and can cause GI mucosal injury, compounding warfarin's anticoagulant effect.",
        "recommendation": "Avoid combination unless benefit clearly outweighs risk. If used together, monitor INR closely and watch for bleeding signs. Consider GI protection with PPI.",
        "clinical_significance": "High risk of serious GI or intracranial bleeding"
    },
    {
        "drug1": "Warfarin",
        "drug2": "Ibuprofen",
        "severity": "major",
        "mechanism": "NSAIDs inhibit platelet function, displace warfarin from protein binding, and can cause GI ulceration",
        "description": "Ibuprofen can increase warfarin levels and effect, significantly elevating bleeding risk.",
        "recommendation": "Avoid if possible. Use paracetamol for pain instead. If NSAID necessary, monitor INR closely and use lowest dose for shortest time.",
        "clinical_significance": "Significantly increased bleeding risk"
    },
    {
        "drug1": "Warfarin",
        "drug2": "Ciprofloxacin",
        "severity": "major",
        "mechanism": "Ciprofloxacin inhibits CYP1A2 and CYP3A4, reducing warfarin metabolism; also alters gut flora",
        "description": "Fluoroquinolones can dramatically increase warfarin effect, sometimes causing dangerous over-anticoagulation.",
        "recommendation": "Monitor INR closely when starting or stopping ciprofloxacin. May need to reduce warfarin dose by 25-50%.",
        "clinical_significance": "INR may increase 2-3x; serious bleeding risk"
    },
    {
        "drug1": "Sertraline",
        "drug2": "Tramadol",
        "severity": "major",
        "mechanism": "Additive serotonergic effect; tramadol inhibits serotonin reuptake and sertraline is an SSRI",
        "description": "Combination can precipitate serotonin syndrome - a potentially life-threatening condition with symptoms including agitation, confusion, rapid heart rate, high blood pressure, dilated pupils, and muscle twitching.",
        "recommendation": "Avoid combination. If both needed, monitor closely for serotonin syndrome symptoms. Use lowest effective doses.",
        "clinical_significance": "Risk of serotonin syndrome - potentially fatal"
    },
    {
        "drug1": "Diazepam",
        "drug2": "Tramadol",
        "severity": "major",
        "mechanism": "Additive CNS and respiratory depression",
        "description": "Both cause CNS depression. Combined use can cause dangerous respiratory depression, excessive sedation, and increased overdose risk.",
        "recommendation": "Avoid combination if possible. If co-prescribed, use minimum doses, monitor closely for respiratory depression, and avoid alcohol.",
        "clinical_significance": "Respiratory depression risk; potentially fatal"
    },
    {
        "drug1": "Metformin",
        "drug2": "Ibuprofen",
        "severity": "moderate",
        "mechanism": "NSAIDs reduce renal blood flow, decreasing metformin excretion and increasing lactic acidosis risk",
        "description": "NSAIDs can worsen renal function, which increases metformin accumulation and risk of lactic acidosis.",
        "recommendation": "Use with caution; monitor renal function. Consider paracetamol for pain instead.",
        "clinical_significance": "Increased lactic acidosis risk with prolonged use"
    },
    {
        "drug1": "Lisinopril",
        "drug2": "Ibuprofen",
        "severity": "moderate",
        "mechanism": "NSAIDs reduce prostaglandin-mediated vasodilation, counteracting ACE inhibitor effect and reducing renal protection",
        "description": "NSAIDs blunt the antihypertensive effect of lisinopril and can worsen renal function, especially in elderly.",
        "recommendation": "Avoid if possible. Monitor blood pressure and renal function. Use paracetamol for pain.",
        "clinical_significance": "Reduced BP control; acute kidney injury risk"
    },
    {
        "drug1": "Lisinopril",
        "drug2": "Metformin",
        "severity": "minor",
        "mechanism": "Minimal pharmacokinetic interaction; both may independently cause hypoglycemia rarely",
        "description": "Generally safe combination commonly used in diabetic hypertension. ACE inhibitors may slightly enhance insulin sensitivity.",
        "recommendation": "Generally safe. Monitor blood glucose and blood pressure. Beneficial combination in diabetic kidney disease.",
        "clinical_significance": "Beneficial combination; monitor glucose"
    },
    {
        "drug1": "Atorvastatin",
        "drug2": "Amlodipine",
        "severity": "minor",
        "mechanism": "Amlodipine is a weak CYP3A4 inhibitor, slightly increasing atorvastatin levels",
        "description": "Amlodipine can modestly increase atorvastatin exposure. Atorvastatin dose should not exceed 40mg with amlodipine.",
        "recommendation": "Generally safe. Cap atorvastatin at 40mg/day. Monitor for muscle symptoms.",
        "clinical_significance": "Slightly increased myopathy risk at high statin doses"
    },
    {
        "drug1": "Simvastatin",
        "drug2": "Amlodipine",
        "severity": "moderate",
        "mechanism": "Amlodipine inhibits CYP3A4, significantly increasing simvastatin concentrations",
        "description": "Amlodipine can increase simvastatin blood levels by up to 77%, significantly increasing myopathy/rhabdomyolysis risk.",
        "recommendation": "Limit simvastatin dose to 20mg/day when co-administered with amlodipine. Consider switching to atorvastatin or pravastatin.",
        "clinical_significance": "Significantly increased myopathy/rhabdomyolysis risk"
    },
    {
        "drug1": "Omeprazole",
        "drug2": "Clopidogrel",
        "severity": "moderate",
        "mechanism": "Omeprazole inhibits CYP2C19, reducing conversion of clopidogrel to its active metabolite",
        "description": "Omeprazole significantly reduces the antiplatelet effect of clopidogrel, potentially increasing cardiovascular event risk.",
        "recommendation": "Use pantoprazole instead (minimal CYP2C19 inhibition). If omeprazole necessary, weigh cardiovascular risk carefully.",
        "clinical_significance": "Reduced antiplatelet protection; increased CV event risk"
    },
    {
        "drug1": "Ciprofloxacin",
        "drug2": "Metformin",
        "severity": "moderate",
        "mechanism": "Ciprofloxacin may alter glucose metabolism and cause both hypoglycemia and hyperglycemia",
        "description": "Fluoroquinolones can unpredictably affect blood glucose, causing both hypo- and hyperglycemia in diabetic patients on metformin.",
        "recommendation": "Monitor blood glucose more frequently during ciprofloxacin course. Educate patient about glucose dysregulation signs.",
        "clinical_significance": "Unpredictable blood glucose changes"
    },
    {
        "drug1": "Aspirin",
        "drug2": "Clopidogrel",
        "severity": "moderate",
        "mechanism": "Additive antiplatelet effects via different mechanisms",
        "description": "Dual antiplatelet therapy significantly increases bleeding risk, particularly GI bleeding. However, this combination is clinically indicated post-ACS and post-stent (DAPT).",
        "recommendation": "Use only when clinically indicated (e.g., post-ACS, coronary stent). Always add PPI for GI protection. Duration of DAPT varies by indication.",
        "clinical_significance": "Increased bleeding risk; however often clinically necessary"
    },
    {
        "drug1": "Sertraline",
        "drug2": "Aspirin",
        "severity": "moderate",
        "mechanism": "SSRIs deplete platelet serotonin, reducing platelet aggregation; additive with aspirin antiplatelet effect",
        "description": "SSRIs combined with NSAIDs/aspirin increase GI bleeding risk 3-fold compared to either alone.",
        "recommendation": "Consider adding PPI for gastroprotection. Monitor for signs of GI bleeding.",
        "clinical_significance": "Increased GI bleeding risk"
    },
    {
        "drug1": "Metoprolol",
        "drug2": "Amlodipine",
        "severity": "minor",
        "mechanism": "Additive blood pressure and heart rate reduction",
        "description": "Generally a beneficial combination for hypertension and angina. May cause excessive bradycardia or hypotension.",
        "recommendation": "Common beneficial combination. Monitor heart rate and blood pressure, especially when initiating or adjusting doses.",
        "clinical_significance": "Beneficial; monitor for excessive BP/HR reduction"
    },
    {
        "drug1": "Diazepam",
        "drug2": "Sertraline",
        "severity": "minor",
        "mechanism": "Additive CNS depression; possible pharmacokinetic interaction via CYP3A4",
        "description": "Combination may cause additive CNS depression. Sertraline may slightly increase diazepam levels.",
        "recommendation": "Monitor for excessive sedation. Use minimum effective doses. Combination sometimes used short-term when initiating antidepressant therapy for anxiety.",
        "clinical_significance": "Additive CNS depression; generally manageable"
    },
    {
        "drug1": "Warfarin",
        "drug2": "Omeprazole",
        "severity": "moderate",
        "mechanism": "Omeprazole inhibits CYP2C19, which contributes to S-warfarin metabolism",
        "description": "Omeprazole may increase warfarin effect, particularly in CYP2C19 poor metabolizers.",
        "recommendation": "Monitor INR when starting or stopping omeprazole. Pantoprazole is a safer alternative with less CYP2C19 inhibition.",
        "clinical_significance": "Moderate increase in anticoagulant effect"
    },
    {
        "drug1": "Atorvastatin",
        "drug2": "Metformin",
        "severity": "minor",
        "mechanism": "Minor interaction; statins may slightly worsen insulin resistance",
        "description": "Generally safe combination used in metabolic syndrome. Statins may modestly increase blood glucose.",
        "recommendation": "Safe to combine. Monitor blood glucose. Benefits of statin therapy in diabetes outweigh modest glycemic impact.",
        "clinical_significance": "Minimal; common beneficial combination"
    },
    {
        "drug1": "Lisinopril",
        "drug2": "Atorvastatin",
        "severity": "minor",
        "mechanism": "No significant pharmacokinetic interaction",
        "description": "Safe and commonly co-prescribed combination for cardiovascular risk reduction.",
        "recommendation": "Safe combination. Standard cardiovascular polypharmacy.",
        "clinical_significance": "No significant interaction; commonly co-prescribed"
    },
    {
        "drug1": "Metoprolol",
        "drug2": "Sertraline",
        "severity": "moderate",
        "mechanism": "Sertraline inhibits CYP2D6, significantly increasing metoprolol plasma levels",
        "description": "Sertraline can triple metoprolol levels through CYP2D6 inhibition, leading to bradycardia and hypotension.",
        "recommendation": "Monitor heart rate and blood pressure closely. Consider dose reduction of metoprolol. Watch for excessive bradycardia.",
        "clinical_significance": "Significantly increased metoprolol levels; bradycardia risk"
    },
    {
        "drug1": "Amoxicillin",
        "drug2": "Warfarin",
        "severity": "moderate",
        "mechanism": "Amoxicillin alters gut flora, reducing vitamin K production; may increase INR",
        "description": "Antibiotics can increase warfarin effect by reducing gut bacterial vitamin K synthesis.",
        "recommendation": "Monitor INR during and after antibiotic course. Patient should maintain consistent vitamin K dietary intake.",
        "clinical_significance": "Moderate INR increase possible"
    },
    {
        "drug1": "Ibuprofen",
        "drug2": "Metoprolol",
        "severity": "moderate",
        "mechanism": "NSAIDs blunt antihypertensive effect via prostaglandin inhibition and sodium retention",
        "description": "Regular NSAID use can reduce the blood pressure lowering effect of metoprolol.",
        "recommendation": "Use paracetamol for pain if possible. If NSAID necessary, monitor blood pressure.",
        "clinical_significance": "Reduced antihypertensive efficacy"
    },
    {
        "drug1": "Paracetamol",
        "drug2": "Warfarin",
        "severity": "moderate",
        "mechanism": "Paracetamol reduces vitamin K-dependent clotting factor synthesis at higher doses (>2g/day regular use)",
        "description": "Regular high-dose paracetamol use can increase INR. Single/low doses appear safe.",
        "recommendation": "Safe for occasional low doses. With regular use >2g/day, monitor INR. Still preferred analgesic over NSAIDs with warfarin.",
        "clinical_significance": "Dose-dependent INR increase with regular high doses"
    },
    {
        "drug1": "Ciprofloxacin",
        "drug2": "Diazepam",
        "severity": "minor",
        "mechanism": "Ciprofloxacin inhibits CYP1A2, slightly increasing diazepam levels",
        "description": "Ciprofloxacin may modestly increase diazepam exposure, potentially increasing sedation.",
        "recommendation": "Monitor for increased sedation. Short antibiotic courses usually clinically insignificant.",
        "clinical_significance": "Modest increase in sedation"
    }
]
