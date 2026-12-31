
import os
import re
from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


# ============================================================
# CONFIGURATION
# ============================================================

CURRENT_DIR = Path(__file__).resolve().parent
FAISS_INDEX_PATH = CURRENT_DIR / "faiss_index"

MODEL_NAME = "qwen2.5:3b"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


# ============================================================
# LANGUAGE DETECTION
# ============================================================

HINGLISH_WORDS = {
    "mera", "meri", "mere", "mujhe", "mujhko", "mujh",
    "kya", "kaise", "kyun", "kyu", "hai", "hain",
    "ho", "hoga", "batao", "bataiye", "samjhao",
    "samjhaiye", "samjha", "karo", "kare", "karna",
    "karu", "karun", "dikhao", "accha", "acha",
    "theek", "kitna", "kitni", "iska", "iske", "iss",
    "nahi", "nahin", "haan", "khana", "khane",
    "kha", "sakta", "sakti", "matlab", "kam",
    "zyada", "badha", "badhi", "ghata", "ghati",
    "meri", "apna", "apni", "aapka", "aapki",
    "bata", "samajh", "chahiye", "karna", "kyunki",
    "report", "dikha", "batao"
}


def detect_language(question):
    """
    Returns:
        'hinglish' for Hinglish or Devanagari input
        'english' for English input

    All Hindi responses use Roman script.
    """

    question = (question or "").strip()

    if not question:
        return "english"

    # Hindi written in Devanagari also receives Roman Hinglish.
    if re.search(r"[\u0900-\u097F]", question):
        return "hinglish"

    words = set(re.findall(r"[a-zA-Z]+", question.lower()))

    if words.intersection(HINGLISH_WORDS):
        return "hinglish"

    return "english"


def get_language_instructions(language):
    if language == "hinglish":
        return """
Respond in simple, natural Hinglish using ONLY English/Roman letters.

STRICT LANGUAGE RULES:
- Never use Devanagari or Hindi script.
- Explain medical information in easy everyday Hinglish.
- Use familiar phrases such as:
  "Aapka result", "iska matlab", "ye test",
  "aapke report mein", "general information".
- Keep medical test names in English.
- Keep medical terms, units and classifications unchanged.
- Do not translate LOW, HIGH, NORMAL or UNDETERMINED.
- Do not use overly formal Hindi.
- Do not change patient values or units.
- Do not switch to Devanagari even if the question is written in Hindi.
"""

    return """
Respond in clear, simple English.
Keep medical terminology recognizable.
Do not alter patient values, units or classifications.
"""


# ============================================================
# MEDICAL PARAMETER ALIASES
# ============================================================

PARAMETER_ALIASES = {
    "Glucose": [
        "glucose", "blood sugar", "sugar level",
        "blood glucose", "sugar"
    ],
    "HbA1c": [
        "hba1c", "hb a1c", "glycated hemoglobin",
        "glycated haemoglobin"
    ],
    "Hemoglobin": [
        "hemoglobin", "haemoglobin", "hemoglobin level",
        "haemoglobin level", "hb"
    ],
    "WBC": [
        "wbc", "white blood cells",
        "white blood cell count", "leukocyte count"
    ],
    "Platelets": [
        "platelets", "platelet count"
    ],
    "HDL": [
        "hdl", "good cholesterol"
    ],
    "Total_Cholesterol": [
        "total cholesterol", "cholesterol level",
        "total cholesterol level"
    ],
    "LDL": [
        "ldl", "bad cholesterol"
    ],
    "Creatinine": [
        "creatinine", "creatinine level"
    ],
    "Albumin": [
        "albumin", "albumin level"
    ],
    "ALT": [
        "alt", "alanine aminotransferase"
    ],
    "AST": [
        "ast", "aspartate aminotransferase"
    ],
    "Bilirubin": [
        "bilirubin", "bilirubin level"
    ],
    "Calcium": [
        "calcium", "calcium level"
    ],
    "RBC": [
        "rbc", "red blood cells", "red blood cell count",
        "rbc count"
    ],
    "HCT": [
        "hct", "hematocrit", "haematocrit"
    ],
    "MCV": [
        "mcv", "mean corpuscular volume"
    ],
    "Urea": [
        "urea", "blood urea", "serum urea"
    ],
    "Uric_Acid": [
        "uric acid", "serum uric acid"
    ],
    "Triglycerides": [
        "triglycerides", "triglyceride", "tg"
    ],
        
}


# ============================================================
# TEST DOCUMENT MAPPING
# ============================================================

TEST_DOCUMENTS = {
    "Glucose": [
        "Blood Glucose Test_ MedlinePlus Medical Test.pdf"
    ],
    "HbA1c": [
        "Hemoglobin A1C (HbA1c) Test_ MedlinePlus Medical Test.pdf"
    ],
    "Hemoglobin": [
        "Hemoglobin Test_ MedlinePlus Medical Test.pdf"
    ],
    "WBC": [
        "Complete Blood Count (CBC)_ MedlinePlus Medical Test.pdf"
    ],
    "Platelets": [
        "Complete Blood Count (CBC)_ MedlinePlus Medical Test.pdf"
    ],
    "HDL": [
        "Cholesterol Levels_ MedlinePlus Medical Test.pdf"
    ],
    "Total_Cholesterol": [
        "Cholesterol Levels_ MedlinePlus Medical Test.pdf"
    ],
    "LDL": [
        "Cholesterol Levels_ MedlinePlus Medical Test.pdf"
    ],
    "Creatinine": [
        "Creatinine Test_ MedlinePlus Medical Test.pdf"
    ],
    "Albumin": [
        "Liver Function Tests_ MedlinePlus Medical Test.pdf"
    ],
    "ALT": [
        "Liver Function Tests_ MedlinePlus Medical Test.pdf"
    ],
    "AST": [
        "Liver Function Tests_ MedlinePlus Medical Test.pdf"
    ],
    "Bilirubin": [
        "Liver Function Tests_ MedlinePlus Medical Test.pdf"
    ],
    "Calcium": [
        "Electrolyte Panel_ MedlinePlus Medical Test.pdf"
    ],
}


TEST_NAMES = {
    "Glucose": "Blood glucose test",
    "HbA1c": "HbA1c test",
    "Hemoglobin": "Hemoglobin test",
    "WBC": "White blood cell count",
    "Platelets": "Platelet count",
    "HDL": "HDL cholesterol test",
    "LDL": "LDL cholesterol test",
    "Total_Cholesterol": "Total cholesterol test",
    "Creatinine": "Creatinine test",
    "Albumin": "Albumin test",
    "ALT": "ALT liver enzyme test",
    "AST": "AST liver enzyme test",
    "Bilirubin": "Bilirubin test",
    "Calcium": "Calcium test",
    "RBC": "Red blood cell count",
    "HCT": "Hematocrit test",
    "MCV": "Mean corpuscular volume test",
    "Urea": "Blood urea test",
    "Uric_Acid": "Uric acid test",
    "Triglycerides": "Triglycerides test",
}


# ============================================================
# FIXED TEST DESCRIPTIONS
# These descriptions are not generated by the LLM.
# ============================================================

TEST_PURPOSES = {
    "Hemoglobin": {
        "english": (
            "Measures the amount of hemoglobin, a protein in red "
            "blood cells that carries oxygen."
        ),
        "hinglish": (
            "Ye test blood mein Hemoglobin ki quantity measure karta "
            "hai. Hemoglobin red blood cells mein present protein hai "
            "jo body mein oxygen carry karta hai."
        )
    },

    "WBC": {
        "english": (
            "Measures white blood cells, which are part of the "
            "body's immune system."
        ),
        "hinglish": (
            "Ye test White Blood Cells (WBC) ki quantity measure karta "
            "hai. WBC body ke immune system ka part hote hain aur "
            "infection se fight karne mein help karte hain."
        )
    },

    "Platelets": {
        "english": (
            "Measures platelets, blood components that help "
            "in blood clotting."
        ),
        "hinglish": (
            "Ye test Platelets ki quantity measure karta hai. "
            "Platelets blood clot banane mein help karte hain, "
            "jisse bleeding control hoti hai."
        )
    },

    "Glucose": {
        "english": (
            "Measures the amount of glucose (blood sugar) in the "
            "sample at the time it was collected. Interpretation "
            "depends on whether the sample was fasting, random, "
            "post-meal or part of an OGTT."
        ),
        "hinglish": (
            "Ye test sample collect hone ke time blood mein glucose "
            "(blood sugar) ki quantity measure karta hai. Result ko "
            "samajhne ke liye ye jaana zaroori hai ki sample fasting, "
            "random, meal ke baad ya OGTT ke dauran liya gaya tha."
        )
    },

    "HbA1c": {
        "english": (
            "Measures glycated hemoglobin and provides an estimate "
            "of average blood glucose over approximately the "
            "previous 2 to 3 months."
        ),
        "hinglish": (
            "HbA1c test glycated hemoglobin measure karta hai. "
            "Ye approximately pichhle 2-3 months ke average blood "
            "glucose ka estimate provide karta hai."
        )
    },

    "HDL": {
        "english": (
            "Measures HDL cholesterol. HDL helps carry cholesterol "
            "from the bloodstream and tissues back to the liver."
        ),
        "hinglish": (
            "Ye test HDL cholesterol measure karta hai. HDL "
            "cholesterol ko bloodstream aur body tissues se liver "
            "tak transport karne mein help karta hai."
        )
    },

    "Total_Cholesterol": {
        "english": (
            "Measures the total amount of cholesterol in the blood."
        ),
        "hinglish": (
            "Ye test blood mein total cholesterol ki quantity "
            "measure karta hai."
        )
    },

    "LDL": {
        "english": (
            "Measures LDL cholesterol, a type of cholesterol "
            "associated with plaque buildup in blood vessels."
        ),
        "hinglish": (
            "Ye test LDL cholesterol measure karta hai. LDL ek type "
            "ka cholesterol hai jo blood vessels mein plaque buildup "
            "ke saath associated hota hai."
        )
    },

    "Creatinine": {
        "english": (
            "Measures creatinine, a waste product produced by normal "
            "muscle metabolism. It is used with other information "
            "to assess kidney function."
        ),
        "hinglish": (
            "Ye test blood mein Creatinine measure karta hai. "
            "Creatinine muscles ke normal metabolism se banne wala "
            "waste product hai. Iska result other information ke "
            "saath kidney function assess karne mein use hota hai."
        )
    },

    "Albumin": {
        "english": (
            "Measures albumin, a major protein found in the blood."
        ),
        "hinglish": (
            "Ye test blood mein Albumin protein ki quantity measure "
            "karta hai. Albumin blood mein present ek major protein hai."
        )
    },

    "ALT": {
        "english": (
            "Measures ALT, an enzyme found mainly in liver cells. "
            "It is one of the tests used when assessing liver health."
        ),
        "hinglish": (
            "Ye test ALT enzyme measure karta hai. ALT mainly liver "
            "cells mein present hota hai aur liver health assess "
            "karne ke liye use hone wale tests mein se ek hai."
        )
    },

    "AST": {
        "english": (
            "Measures AST, an enzyme found in the liver and other "
            "body tissues. It is not specific to the liver alone."
        ),
        "hinglish": (
            "Ye test AST enzyme measure karta hai. AST liver ke "
            "saath body ke other tissues mein bhi present hota hai, "
            "isliye ye sirf liver-specific test nahi hai."
        )
    },

    "Bilirubin": {
        "english": (
            "Measures bilirubin, a yellow pigment produced during "
            "the breakdown of red blood cells. The liver processes "
            "bilirubin."
        ),
        "hinglish": (
            "Ye test Bilirubin measure karta hai. Bilirubin ek yellow "
            "pigment hai jo red blood cells ke breakdown ke dauran "
            "banta hai. Liver isko process karta hai."
        )
    },

    "Calcium": {
        "english": (
            "Measures the amount of calcium in the blood. Blood "
            "calcium does not directly represent all calcium stored "
            "in the bones."
        ),
        "hinglish": (
            "Ye test blood mein Calcium ki quantity measure karta "
            "hai. Blood calcium level se body aur bones mein stored "
            "total calcium ka direct estimate nahi milta."
        )
    },
    "RBC": {
        "english": (
            "Measures the number of red blood cells in the blood. "
            "Red blood cells carry oxygen throughout the body."
        ),
        "hinglish": (
            "Ye test blood mein Red Blood Cells ki quantity measure "
            "karta hai. RBC body ke different parts tak oxygen "
            "pahunchane mein help karte hain."
        )
    },

    "HCT": {
        "english": (
            "Measures the percentage of blood volume occupied "
            "by red blood cells."
        ),
        "hinglish": (
            "Ye test batata hai ki blood ke total volume ka kitna "
            "percentage Red Blood Cells occupy karte hain."
        )
    },

    "MCV": {
        "english": (
            "Measures the average size or volume of red blood cells."
        ),
        "hinglish": (
            "Ye test Red Blood Cells ka average size ya volume "
            "measure karta hai."
        )
    },

    "Urea": {
        "english": (
            "Measures urea in the blood, a waste product formed "
            "when the body breaks down protein."
        ),
        "hinglish": (
            "Ye test blood mein Urea measure karta hai. Urea protein "
            "breakdown ke process mein banne wala waste product hai."
        )
    },

    "Uric_Acid": {
        "english": (
            "Measures uric acid in the blood, a substance produced "
            "when the body breaks down purines."
        ),
        "hinglish": (
            "Ye test blood mein Uric Acid measure karta hai. "
            "Purines breakdown hone par Uric Acid produce hota hai."
        )
    },

    "Triglycerides": {
        "english": (
            "Measures triglycerides, a type of fat present in "
            "the blood that the body uses for energy."
        ),
        "hinglish": (
            "Ye test blood mein Triglycerides measure karta hai. "
            "Triglycerides ek type ka fat hai jise body energy "
            "ke liye use karti hai."
        )
    },
}


# ============================================================
# REPORT SUMMARY INTENT
# ============================================================

REPORT_SUMMARY_PHRASES = (
    "explain my report",
    "explain report",
    "summarize my report",
    "summarise my report",
    "summary of my report",
    "analyze my report",
    "analyse my report",
    "overall report",
    "full report",
    "all test results",
    "explain all results",
    "report summary",
    "complete report",
    "how many parameters are normal",
    "how many parameters are high",
    "how many parameters are low",
    "how many tests are normal",
    "how many tests are high",
    "how many tests are low",
    "which parameters are normal",
    "which parameters are high",
    "which parameters are low",
    "show my report results",
    "what is my overall report status",
    "count normal parameters",
    "count high parameters",
    "count low parameters",
)


HINGLISH_SUMMARY_PHRASES = (
    "meri report",
    "mera report",
    "report samjhao",
    "report batao",
    "report explain",
    "poori report",
    "puri report",
    "sabhi results",
    "all results samjhao",
    "saare results",
    "sab results",
    "report ka matlab",
    "report ka summary",
)


def is_report_summary_question(question):
    q = re.sub(r"\s+", " ", (question or "").lower()).strip()

    if any(x in q for x in REPORT_SUMMARY_PHRASES):
        return True

    return any(x in q for x in HINGLISH_SUMMARY_PHRASES)


# ============================================================
# LOAD LOCAL OLLAMA MODEL
# ============================================================



def load_llm():
    groq_api_key = os.getenv("GROQ_API_KEY")

    if groq_api_key:
        print("Loading Groq cloud model...")

        llm = ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0.1,
            max_tokens=600,
            api_key=groq_api_key
        )

        print("Groq model loaded successfully.")
        return llm

    print("Loading local Ollama model...")

    llm = ChatOllama(
        model=MODEL_NAME,
        temperature=0.1,
        num_predict=600
    )

    print("Ollama loaded successfully.")
    return llm

# ============================================================
# LOAD FAISS DATABASE
# ============================================================

def load_database():
    if not FAISS_INDEX_PATH.exists():
        raise FileNotFoundError(
            f"FAISS index not found: {FAISS_INDEX_PATH}"
        )

    print("Loading FAISS database...")

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    db = FAISS.load_local(
        str(FAISS_INDEX_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    print("FAISS database loaded successfully.")
    return db


def initialize_chatbot():
    return load_llm(), load_database()


# ============================================================
# REPORT DATA HELPERS
# ============================================================

def get_parameters(analysis_results):
    if not isinstance(analysis_results, dict):
        return {}

    return analysis_results.get("parameters", {}) or {}


def detect_requested_parameters(question, analysis_results):
    params = get_parameters(analysis_results)
    q = (question or "").lower()

    matches = []

    for parameter in params:
        aliases = PARAMETER_ALIASES.get(
            parameter,
            [parameter.lower()]
        )

        for alias in sorted(aliases, key=len, reverse=True):
            if not alias:
                continue

            pattern = (
                r"(?<![a-z0-9])"
                + re.escape(alias.lower())
                + r"(?![a-z0-9])"
            )

            if re.search(pattern, q):
                matches.append(parameter)
                break

    return matches


def get_test_name(parameter):
    return TEST_NAMES.get(
        parameter,
        parameter.replace("_", " ")
    )


def get_parameter_details(
    parameter,
    analysis_results,
    report_data=None
):
    details = dict(
        get_parameters(analysis_results).get(parameter, {}) or {}
    )

    report_data = report_data or {}
    raw = report_data.get(parameter)

    if isinstance(raw, dict):
        if details.get("value") is None and "value" in raw:
            details["value"] = raw["value"]

        if not details.get("unit"):
            details["unit"] = raw.get("unit")

    units = report_data.get("_units", {})

    if not details.get("unit") and isinstance(units, dict):
        details["unit"] = units.get(parameter)

    details["unit"] = (
        details.get("unit") or "Unit not provided"
    )

    return details


def format_number(value):
    """
    Remove unnecessary trailing .0 from whole numbers.
    Preserve actual fractional values.
    """

    if isinstance(value, bool):
        return str(value)

    if isinstance(value, float):
        if value.is_integer():
            return str(int(value))

        return str(value)

    if isinstance(value, str):
        try:
            number = float(value)

            if number.is_integer():
                return str(int(number))

        except (ValueError, TypeError):
            pass

    return str(value)


def display_value(details):
    value = details.get("value")
    unit = details.get("unit") or "Unit not provided"

    if value is None:
        return "Not available"

    return f"{format_number(value)} {unit}"


# ============================================================
# DOCUMENT RETRIEVAL
# ============================================================

def _source_name(doc):
    return os.path.basename(
        str(doc.metadata.get("source", "Unknown"))
    )


def build_queries(parameter, details):
    test_name = get_test_name(parameter)
    unit = details.get("unit")

    queries = [
        f"{test_name} what the test measures and interpretation",
        f"{test_name} laboratory reference interval and units",
        f"{test_name} factors affecting test results",
    ]

    if unit and unit != "Unit not provided":
        queries.insert(
            0,
            f"{test_name} information in {unit}"
        )

    if parameter == "Glucose":
        queries += [
            "fasting blood glucose test interpretation",
            "random blood glucose test interpretation",
            "post meal blood glucose test interpretation",
            "oral glucose tolerance test interpretation",
        ]

    elif parameter == "HbA1c":
        queries += [
            "HbA1c test interpretation",
            "HbA1c reference information and factors affecting results",
        ]

    return queries


def retrieve_reference_information(parameter, details, db):
    found = []
    seen = set()

    for query in build_queries(parameter, details):
        try:
            docs = db.similarity_search(query, k=6)

        except Exception as exc:
            print(f"Retrieval error for {parameter}: {exc}")
            continue

        for doc in docs:
            key = (
                _source_name(doc),
                doc.metadata.get("page"),
                doc.page_content
            )

            if key not in seen:
                seen.add(key)
                found.append(doc)

    preferred_names = {
        x.lower()
        for x in TEST_DOCUMENTS.get(parameter, [])
    }

    preferred = [
        d for d in found
        if _source_name(d).lower() in preferred_names
    ]

    return (preferred or found)[:5]


def format_documents(documents):
    parts = []

    for doc in documents:
        parts.append(
            f"Source: {_source_name(doc)}\n"
            f"Page: {doc.metadata.get('page', 'Unknown')}\n"
            f"Information:\n{doc.page_content.strip()}"
        )

    return "\n\n".join(parts)


def collect_sources(documents):
    result = []

    for doc in documents:
        label = (
            f"{_source_name(doc)} "
            f"(Page {doc.metadata.get('page', 'Unknown')})"
        )

        if label not in result:
            result.append(label)

    return result


# ============================================================
# MEDICAL DISCLAIMER
# ============================================================

def get_disclaimer(language):
    if language == "hinglish":
        return (
            "\n\n**Important:** Ye information sirf educational "
            "purpose ke liye hai, medical diagnosis nahi. Apne "
            "results ki correct interpretation ke liye qualified "
            "healthcare professional se consult karein."
        )

    return (
        "\n\n**Important:** This information is for educational "
        "purposes only and is not a medical diagnosis. Consult "
        "a qualified healthcare professional for interpretation "
        "of your results."
    )


# ============================================================
# PARAMETER-SPECIFIC HEALTH INSIGHTS
# ============================================================

def generate_health_insights(
    question,
    parameter,
    details,
    documents,
    llm,
    language="english"
):
    report_range = details.get("reference_range") or "Not provided"
    status = details.get("status", "UNDETERMINED")
    patient_value = display_value(details)

    test_context = (
        details.get("test_type")
        or details.get("test_condition")
        or details.get("test_context")
        or "Not provided"
    )

    # Patient's report information
    if language == "hinglish":
        result_part = (
            "### Aapka Result\n"
            f"- **{parameter}:** {patient_value}\n"
            f"- **Report Status:** {status}\n"
            f"- **Report Reference Range:** {report_range}"
        )
    else:
        result_part = (
            "### Your Result\n"
            f"- **{parameter}:** {patient_value}\n"
            f"- **Report Status:** {status}\n"
            f"- **Reference Range on Your Report:** {report_range}"
        )

    # If no medical documents are retrieved
    if not documents:
        if language == "hinglish":
            generated = (
                "### General Reference\n"
                "Is test ke baare mein sufficient medical "
                "information database mein nahi mili.\n\n"
                "### What It Means\n"
                "Aapki report mein result available hai, lekin "
                "reference range aur test context ke bina "
                "reliable interpretation possible nahi hai.\n\n"
                "### General Suggestions\n"
                "Apne result ko healthcare professional ke "
                "saath discuss karein."
            )
        else:
            generated = (
                "### General Reference\n"
                "The medical knowledge database did not provide "
                "enough information about this test.\n\n"
                "### What It Means\n"
                "Your report contains a result, but a reliable "
                "interpretation requires the applicable reference "
                "range and test context.\n\n"
                "### General Suggestions\n"
                "Discuss your result with a healthcare professional."
            )

        return result_part + "\n\n" + generated + get_disclaimer(language)

    if language == "hinglish":
        section_rules = """
Write ONLY these three sections:
### General Reference
### What It Means
### General Suggestions

Use simple Roman Hinglish.
Never use Devanagari script.
Keep the explanation beginner-friendly.
"""
    else:
        section_rules = """
Write ONLY these three sections:
### General Reference
### What It Means
### General Suggestions

Use simple English.
Keep the explanation beginner-friendly.
"""

    prompt = ChatPromptTemplate.from_template("""
You are a cautious medical report education assistant.

{language_instructions}

IMPORTANT PATIENT REPORT DATA:
Parameter: {parameter}
Patient's measured result: {patient_value}
Report status: {status}
Reference range on report: {report_range}
Test type or timing: {test_context}

The patient result above is authoritative information taken
directly from the report.

STRICT RULES:
1. Never say that the patient's actual number is missing
   when a measured result is provided above.

2. Never change, invent, or misquote the patient's result.

3. The result is already displayed separately. Do not repeat
   it unnecessarily in your explanation.

4. Explain what the parameter measures using the documents.

5. Do not diagnose or prescribe medicines.

6. NEVER use general adult reference ranges to classify
   the patient's individual result.

7. Only classify a patient's result as HIGH or LOW if the
   patient's own report provides a suitable reference range.

8. If the report reference range is missing, maintain the
   UNDETERMINED status. Clearly explain that the result
   cannot be reliably classified from the available report.

9. Do not assume the patient's age, sex, pregnancy status,
   medical history or other personal details.

10. For glucose, do not assume fasting, random or post-meal
    testing if the test type is not provided.

11. Never recommend iron supplements, medicines or specific
    treatments. Explain that a healthcare professional can
    investigate possible causes if needed.

12. Suggestions must be limited to general health education.

13. Use only the medical document excerpts for medical facts.

{section_rules}

DOCUMENT EXCERPTS:
{context}

USER QUESTION:
{question}

Now answer the user's question using the report information
and the medical document excerpts.
""")

    try:
        response = (prompt | llm).invoke({
            "context": format_documents(documents),
            "question": question,
            "parameter": parameter,
            "patient_value": patient_value,
            "status": status,
            "report_range": report_range,
            "test_context": test_context,
            "language_instructions": get_language_instructions(language),
            "section_rules": section_rules
        })

        generated = response.content.strip()

        if not generated:
            generated = "Retrieved information was insufficient."

    except Exception as exc:
        print("Generation error:", exc)

        if language == "hinglish":
            generated = (
                "### General Reference\n"
                "Medical information ka summary generate nahi ho saka.\n\n"
                "### What It Means\n"
                "Available information ke basis par result "
                "ki reliable interpretation possible nahi hai.\n\n"
                "### General Suggestions\n"
                "Healthcare professional se discuss karein."
            )
        else:
            generated = (
                "### General Reference\n"
                "The medical information could not be summarized.\n\n"
                "### What It Means\n"
                "A reliable interpretation cannot be generated "
                "from the available information.\n\n"
                "### General Suggestions\n"
                "Please discuss the result with a healthcare professional."
            )

        # Safety check for undetermined report results
    if status == "UNDETERMINED" or report_range == "Not provided":

        # Keep only the general medical explanation generated by AI
        generated = generated.split("### What It Means")[0].strip()
        generated = generated.split("### General Reference")[0].strip()
        generated = generated.split("### General Suggestions")[0].strip()

        if language == "hinglish":
            generated += (
                "\n\n### What It Means\n"
                "Aapki report mein test result available hai, lekin "
                "lab ki reference range provide nahi ki gayi hai. "
                "Isliye is result ko reliably normal ya abnormal "
                "classify nahi kiya ja sakta.\n\n"
                "### General Suggestions\n"
                "Apni complete report healthcare professional ko "
                "dikhayein. Woh aapki age, medical history aur "
                "other test results ko consider karke interpretation "
                "kar sakte hain. Bina medical evaluation ke "
                "supplements ya medicines start na karein."
            )
        else:
            generated += (
                "\n\n### What It Means\n"
                "Your report contains a measured result, but the "
                "laboratory reference range has not been provided. "
                "Therefore, this result cannot be reliably classified "
                "as normal or abnormal using the available information.\n\n"
                "### General Suggestions\n"
                "Discuss your complete report with a healthcare "
                "professional. They can consider your age, medical "
                "history and other test results when interpreting it. "
                "Do not start supplements or medicines without "
                "appropriate medical advice."
            )        

    return (
        result_part
        + "\n\n"
        + generated
        + get_disclaimer(language)
    )


# ============================================================
# COMPLETE REPORT SUMMARY
# ============================================================

def build_report_summary(
    question,
    report_data,
    analysis_results,
    llm,
    db,
    language="english"
):
    params = get_parameters(analysis_results)

    if not params:
        if language == "hinglish":
            message = (
                "Report ke analyzed parameters nahi mile. "
                "analyze_report() ke output ko check karein."
            )
        else:
            message = (
                "No analyzed report parameters were found. "
                "Check analyze_report() output."
            )

        return {
            "answer": message + get_disclaimer(language),
            "sources": []
        }

    if language == "hinglish":
        rows = [
            "## Aapki Report ka Summary",
            "",
            "Ye educational information hai, medical diagnosis nahi.",
            "",
            "| Test | Reported Result | Status | Reference Range |",
            "|---|---:|---|---|",
        ]
    else:
        rows = [
            "## Your Report Summary",
            "",
            "This is an educational summary, not a diagnosis.",
            "",
            "| Test | Reported Result | Status | Reference Range |",
            "|---|---:|---|---|",
        ]

    sources = []

    for parameter in params:
        details = get_parameter_details(
            parameter,
            analysis_results,
            report_data
        )

        value = display_value(details).replace("|", "/")

        status = str(
            details.get("status", "UNDETERMINED")
        )

        ref = str(
            details.get("reference_range") or "Not provided"
        ).replace("|", "/")

        rows.append(
            f"| {parameter} | {value} | {status} | {ref} |"
        )

    # Retrieve sources for the tests.
    # Retrieved text is not treated as a numeric reference range.
    for parameter in params:
        details = get_parameter_details(
            parameter,
            analysis_results,
            report_data
        )

        docs = retrieve_reference_information(
            parameter,
            details,
            db
        )

        sources.extend(collect_sources(docs))

    # Deterministic test descriptions.
    if language == "hinglish":
        rows += [
            "",
            "### Ye Tests Kya Measure Karte Hain",
        ]
    else:
        rows += [
            "",
            "### What These Tests Measure",
        ]

    for parameter in params:
        descriptions = TEST_PURPOSES.get(parameter)

        if descriptions:
            description = descriptions[language]
        else:
            if language == "hinglish":
                description = (
                    "Is test ka purpose explain karne ke liye "
                    "verified description available nahi hai."
                )
            else:
                description = (
                    "A verified description for this test "
                    "is not available."
                )

        rows.append(f"- **{parameter}:** {description}")

    if language == "hinglish":
        rows += [
            "",
            "### Status Ko Kaise Samjhein",
            "- LOW, HIGH aur NORMAL report-analysis logic ke "
            "classifications hain; ye medical diagnosis nahi hain.",
            "- UNDETERMINED ka matlab hai ki available information "
            "se supported classification nahi ho saka.",
            "",
            "### Important Context",
            "Har laboratory ki Units aur Reference Ranges different "
            "ho sakti hain. Glucose interpretation is baat par bhi "
            "depend karti hai ki sample fasting, random, meal ke baad "
            "ya OGTT ke dauran liya gaya tha. Missing information "
            "ka system ko guess nahi karna chahiye.",
            "",
            "### General Suggestions",
            "- LOW ya HIGH results ko qualified healthcare "
            "professional ke saath discuss karein.",
            "- Apni circumstances ke according balanced diet, "
            "regular physical activity aur adequate sleep maintain karein.",
            "- Is summary ke basis par medicines ya supplements "
            "start, stop ya change na karein.",
            "",
            "*Doctor ko complete report, symptoms, medical history "
            "aur laboratory-specific reference ranges ke basis par "
            "results interpret karne chahiye.*",
        ]
    else:
        rows += [
            "",
            "### Understanding the Status",
            "- LOW, HIGH and NORMAL are classifications returned "
            "by the report-analysis logic using available report "
            "reference information; they are not diagnoses.",
            "- UNDETERMINED means the system could not make "
            "a supported classification.",
            "",
            "### Important Context",
            "Units and reference intervals vary by laboratory. "
            "Glucose interpretation also depends on whether the "
            "sample was fasting, random, post-meal or part of an "
            "oral glucose tolerance test. The system must not "
            "assume missing conditions.",
            "",
            "### General Suggestions",
            "- Review LOW or HIGH results with a qualified healthcare professional.",
            "- Maintain balanced eating, regular physical activity "
            "and adequate sleep, as appropriate for your circumstances.",
            "- Do not start, stop or change medicines or supplements "
            "based on this summary.",
            "",
            "*A clinician should interpret results using the complete "
            "report, symptoms, medical history and laboratory-specific "
            "reference intervals.*",
        ]

    answer = "\n".join(rows) + get_disclaimer(language)

    return {
        "answer": answer,
        "sources": list(dict.fromkeys(sources))
    }


# ============================================================
# GENERAL MEDICAL QUESTIONS
# ============================================================

def answer_general_question(question, llm, db, language="english"):
    try:
        docs = db.similarity_search(question, k=5)

        if not docs:
            if language == "hinglish":
                message = (
                    "Local medical knowledge database mein is "
                    "question se related sufficient information nahi mili."
                )
            else:
                message = (
                    "I could not find relevant information in "
                    "the local medical knowledge database."
                )

            return {
                "answer": message + get_disclaimer(language),
                "sources": []
            }

        prompt = ChatPromptTemplate.from_template("""
You are a cautious medical education assistant.

{language_instructions}

Answer using ONLY the supplied document excerpts.

Rules:
- Use simple language.
- Do not diagnose or prescribe medication.
- Do not invent facts or reference ranges.
- If the documents do not answer the question, say so.
- Mention important limitations.
- Never use Devanagari script.

Give a concise answer.

DOCUMENTS:
{context}

QUESTION:
{question}
""")

        response = (prompt | llm).invoke({
            "context": format_documents(docs),
            "question": question,
            "language_instructions": get_language_instructions(language)
        })

        return {
            "answer": (
                response.content.strip()
                + get_disclaimer(language)
            ),
            "sources": collect_sources(docs)
        }

    except Exception as exc:
        print("General question error:", exc)

        if language == "hinglish":
            message = (
                "Sorry, answer generate karte waqt problem aayi. "
                "Please dobara try karein."
            )
        else:
            message = (
                "Sorry, something went wrong while answering."
            )

        return {
            "answer": message + get_disclaimer(language),
            "sources": []
        }


# ============================================================
# MAIN QUESTION HANDLER
# ============================================================

def ask_question(
    question,
    llm,
    db,
    report_data=None,
    analysis_results=None
):
    if not question or not question.strip():
        return {
            "answer": "Please enter a question.",
            "sources": []
        }

    language = detect_language(question)

    print(f"\nDetected language: {language}")
    print("Searching medical knowledge database...")

    # 1. Full report summary
    if is_report_summary_question(question):
        return build_report_summary(
            question,
            report_data or {},
            analysis_results or {},
            llm,
            db,
            language
        )

    # 2. Parameter-specific question
    requested = detect_requested_parameters(
        question,
        analysis_results
    )

    if requested:
        answers = []
        sources = []

        for parameter in requested:
            details = get_parameter_details(
                parameter,
                analysis_results,
                report_data
            )

            print(
                f"Retrieving reference information for {parameter}..."
            )

            docs = retrieve_reference_information(
                parameter,
                details,
                db
            )

            answers.append(
                generate_health_insights(
                    question,
                    parameter,
                    details,
                    docs,
                    llm,
                    language
                )
            )

            sources.extend(collect_sources(docs))

        return {
            "answer": "\n\n---\n\n".join(answers),
            "sources": list(dict.fromkeys(sources))
        }

    # 3. General medical question
    return answer_general_question(
        question,
        llm,
        db,
        language
    )


# ============================================================
# STANDALONE CHATBOT TEST
# ============================================================

def main():
    print("\nMedical Report AI - Ollama Chatbot")
    print("Supported responses: English and Roman Hinglish")
    print("Automatic language detection enabled.")
    print("Hindi-script input will receive Roman Hinglish responses.")

    try:
        llm, db = initialize_chatbot()

    except Exception as exc:
        print("Initialization failed:", exc)
        return

    while True:
        question = input("\nYou: ").strip()

        if question.lower() in {"exit", "quit", "stop"}:
            print("Chatbot stopped.")
            break

        if question:
            result = ask_question(
                question=question,
                llm=llm,
                db=db
            )

            print("\nAssistant:\n" + result["answer"])

            if result["sources"]:
                print("\nSources:")

                for source in result["sources"]:
                    print("-", source)


if __name__ == "__main__":
    main()
