import re
import os

# ==========================================
# STEP 1: DEFINE FILE PATHS
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

EXTRACTED_FILE = os.path.join(
    BASE_DIR,
    "extracted_text.txt"
)

CLEANED_FILE = os.path.join(
    BASE_DIR,
    "cleaned_text.txt"
)


# ==========================================
# STEP 2: READ OCR EXTRACTED TEXT
# ==========================================

if not os.path.exists(EXTRACTED_FILE):
    raise FileNotFoundError(
        "Extracted text file not found. "
        "Please run OCR first."
    )

with open(
    EXTRACTED_FILE,
    "r",
    encoding="utf-8"
) as file:
    text = file.read()


# ==========================================
# STEP 3: FIX COMMON OCR MISTAKES
# ==========================================

# Fix common medical unit mistakes
text = re.sub(
    r"gldL",
    "g/dL",
    text,
    flags=re.IGNORECASE
)

text = re.sub(
    r"millionluL",
    "million/uL",
    text,
    flags=re.IGNORECASE
)

text = re.sub(
    r"luL",
    "/uL",
    text,
    flags=re.IGNORECASE
)

text = re.sub(
    r"l\s+uL",
    "/uL",
    text,
    flags=re.IGNORECASE
)

# Fix common spacing issues in units
text = re.sub(
    r"mg\s*/\s*dl",
    "mg/dL",
    text,
    flags=re.IGNORECASE
)

text = re.sub(
    r"g\s*/\s*dl",
    "g/dL",
    text,
    flags=re.IGNORECASE
)


# ==========================================
# STEP 4: NORMALIZE SPACES
# ==========================================

# Remove extra spaces and tabs
text = re.sub(r"[ \t]+", " ", text)

# Remove unnecessary blank lines
text = re.sub(r"\n\s*\n+", "\n", text)

# Remove spaces at the beginning and end
text = text.strip()


# ==========================================
# STEP 5: CLEAN INDIVIDUAL LINES
# ==========================================

lines = [
    line.strip()
    for line in text.splitlines()
    if line.strip()
]

cleaned_text = "\n".join(lines)


# ==========================================
# STEP 6: SAVE CLEANED TEXT
# ==========================================

with open(
    CLEANED_FILE,
    "w",
    encoding="utf-8"
) as file:
    file.write(cleaned_text)


# ==========================================
# STEP 7: DISPLAY RESULT
# ==========================================

print("\n===== TEXT CLEANING COMPLETED =====\n")

print("Cleaned text saved successfully!")

print("File:", CLEANED_FILE)

print("\n===== CLEANED TEXT PREVIEW =====\n")

print(cleaned_text)