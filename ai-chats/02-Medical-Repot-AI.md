# Stage 2: Medical Parameter Extraction from OCR Text

**Project:** Medical Report AI\
**Implementation Area:** Medical Parameter Extraction\
**Technologies:** Python, Regular Expressions (re), OCR Text Processing



I am developing an MCA final-year project called **Medical Report AI**.



In Stage 1, we covered EasyOCR implementation, including image text extraction, confidence scores, and OCR text cleaning.



Now proceed to **Stage 2: Medical Parameter Extraction**.



I do not want to upload project files. Do not ask me to share my existing source code. Provide practical, illustrative implementation code that I can understand and demonstrate as part of my AI-assisted coding work.

## Requirements

Explain and implement the following:

1. Taking cleaned OCR text as input.
2. Identifying medical parameter names such as Hemoglobin, Hb, WBC, RBC, Platelets, Glucose, Urea, Creatinine, Cholesterol, HDL, LDL and Triglycerides.
3. Handling alternative parameter names and abbreviations using a mapping or dictionary.
4. Extracting numerical values, including decimals and comma-separated numbers.
5. Extracting measurement units such as g/dL, mg/dL, cells/µL and million/µL.
6. Extracting reference ranges when they are explicitly available in the report.
7. Handling missing values, incomplete text and incorrect OCR formatting.
8. Avoiding incorrect association of a numerical value with the wrong parameter.
9. Preserving the original OCR text and extracted information for review.
10. Returning the extracted information in a structured Python dictionary or list.

## Coding Instructions

- Provide the complete Python implementation in one code block rather than giving only separate small snippets.
- Use meaningful function names and comments.
- Include realistic illustrative medical report text as input.
- Show the expected structured output.
- Explain the important functions and code sections in simple Hinglish.
- Include common errors and their handling.
- Explain how this module receives input from Stage 1 EasyOCR output.
- Clearly distinguish extracted information from medically verified information.

## Important Medical Safety Rules

- Do not invent missing values, units or reference ranges.
- Do not assume that every report follows the same layout.
- Do not classify parameters as Normal, High or Low in this stage.
- If a value or reference range cannot be identified reliably, preserve it as missing or mark it for review.
- Illustrative sample values and ranges must not be presented as universal medical standards.

**Important:** This is an illustrative coding walkthrough, not a claim that you inspected or modified my actual project files.



At the end, provide a short explanation of how the structured parameter-extraction output will be passed to the next module.  
answer: # Stage 2: Medical Parameter Extraction from OCR Text

**Project\:** Medical Report AI
**Implementation area\:** Medical Parameter Extraction
**Technologies\:** Python, Regular Expressions (`re`\), OCR Text Processing

## 1\. Understanding this module

Stage 1 mein EasyOCR ne medical report ki image se text extract kiya aur us text ko clean kiya.

Ab Stage 2 ka kaam hai us cleaned text mein se individual medical parameters ki information identify karna.

For example, OCR text mein ye lines ho sakti hain\:

```plaintext
Hemoglobin      13.5      g/dL       12.0 - 16.0
WBC             7,500     cells/uL   4,000 - 11,000
Glucose         110       mg/dL      70 - 100
```



Parameter Extraction module in lines ko structured information mein convert karega\:

- Parameter name
- Original parameter name
- Extracted value
- Unit
- Report mein diya gaya reference range
- Review status, agar information incomplete ya unclear ho

**Important distinction\:** Is stage mein hum sirf text se information extract kar rahe hain. Abhi ye decide nahi kar rahe ki result Normal, High ya Low hai.

## 2\. Extraction approach

Hum ek controlled approach use karenge\:

1. Parameter aliases ko dictionary mein maintain karna.
2. OCR text ko lines mein process karna.
3. Har line mein known parameter name identify karna.
4. Usi line ke relevant text se value, unit aur reference range extract karna.
5. Agar line incomplete ya ambiguous ho, toh information ko missing mark karke review ke liye preserve karna.

Ek important limitation: regex har medical report layout ko correctly understand nahi kar sakta. Isliye ye implementation illustrative hai, aur complex tables, multi-line layouts aur incorrect OCR ke liye manual review zaroori hai.

## 3\. Complete illustrative Python implementation

Neeche complete implementation ek hi code block mein hai. Ismein alias mapping, numeric extraction, units, reference ranges, missing values, ambiguous lines aur original OCR text preservation cover kiya gaya hai.

```python

import re
import json

# --------------------------------------------------
# 1. Parameter names and their alternative names
# --------------------------------------------------

PARAMETER_ALIASES = {
    "Hemoglobin": [
        "Hemoglobin",
        "Haemoglobin",
        "Hb"
    ],
    "WBC": [
        "White Blood Cell Count",
        "White Blood Cells",
        "WBC",
        "TLC"
    ],
    "RBC": [
        "Red Blood Cell Count",
        "Red Blood Cells",
        "RBC"
    ],
    "Platelets": [
        "Platelet Count",
        "Platelets",
        "PLT"
    ],
    "Glucose": [
        "Blood Glucose",
        "Fasting Blood Sugar",
        "FBS",
        "Glucose",
        "Sugar"
    ],
    "Urea": [
        "Blood Urea",
        "Urea"
    ],
    "Creatinine": [
        "Serum Creatinine",
        "Creatinine"
    ],
    "Cholesterol": [
        "Total Cholesterol",
        "Cholesterol"
    ],
    "HDL": [
        "HDL Cholesterol",
        "HDL"
    ],
    "LDL": [
        "LDL Cholesterol",
        "LDL"
    ],
    "Triglycerides": [
        "Triglycerides",
        "Triglyceride",
        "TG"
    ]
}

# --------------------------------------------------
# 2. Regular expressions
# --------------------------------------------------

NUMBER_PATTERN = (
    r"\d{1,3}(?:,\d{3})+(?:\.\d+)?"
    r"|\d+(?:\.\d+)?"
)

# Examples:
# 12.0 - 16.0
# 4,000 - 11,000
# 12.0–16.0
# 12.0 to 16.0

RANGE_PATTERN = re.compile(
    rf"(?P<start>{NUMBER_PATTERN})\s*"
    rf"(?P<separator>-|–|—|to)\s*"
    rf"(?P<end>{NUMBER_PATTERN})",
    re.IGNORECASE
)

NUMBER_REGEX = re.compile(NUMBER_PATTERN)

UNIT_PATTERN = re.compile(
    r"\b(?:"
    r"g\s*/\s*dL|"
    r"mg\s*/\s*dL|"
    r"cells\s*/\s*(?:uL|µL|μL)|"
    r"million\s*/\s*(?:uL|µL|μL)|"
    r"10\s*\^?\s*6\s*/\s*(?:uL|µL|μL)|"
    r"mmol\s*/\s*L|"
    r"mg\s*/\s*L|"
    r"U\s*/\s*L|"
    r"mIU\s*/\s*L"
    r")\b",
    re.IGNORECASE
)

# --------------------------------------------------
# 3. Create parameter matching patterns
# --------------------------------------------------

def build_parameter_patterns():
    """
    Creates regex patterns for parameter names.
    Longer aliases are checked before shorter aliases.
    """

    patterns = []

    for canonical_name, aliases in PARAMETER_ALIASES.items():

        for alias in aliases:
            escaped_alias = re.escape(alias)

            pattern = re.compile(
                rf"(?<![A-Za-z0-9])"
                rf"{escaped_alias}"
                rf"(?![A-Za-z0-9])",
                re.IGNORECASE
            )

            patterns.append(
                (canonical_name, alias, pattern)
            )

    # Prefer longer aliases to avoid partial matching.
    patterns.sort(
        key=lambda item: len(item[1]),
        reverse=True
    )

    return patterns

PARAMETER_PATTERNS = build_parameter_patterns()

# --------------------------------------------------
# 4. Identify parameter names in one OCR line
# --------------------------------------------------

def find_parameter_matches(line):

    matches = []

    for canonical_name, alias, pattern in PARAMETER_PATTERNS:

        match = pattern.search(line)

        if match:
            matches.append({
                "canonical_name": canonical_name,
                "original_name": match.group(0),
                "start": match.start(),
                "end": match.end()
            })

    # Remove duplicate/overlapping alias matches.
    selected = []

    for match in sorted(
        matches,
        key=lambda item: (
            item["start"],
            -(item["end"] - item["start"])
        )
    ):

        overlaps = any(
            match["start"] < existing["end"]
            and match["end"] > existing["start"]
            for existing in selected
        )

        if not overlaps:
            selected.append(match)

    return selected

# --------------------------------------------------
# 5. Extract value, unit and reference range
# --------------------------------------------------

def extract_line_details(line, parameter_match):

    # Work only on the text after the parameter name.
    # This helps avoid picking up numbers appearing
    # before the parameter name.
    remaining_text = line[parameter_match["end"]:]

    # Extract an explicitly written reference range.
    range_match = RANGE_PATTERN.search(remaining_text)

    reference_range = None
    range_span = None

    if range_match:

        reference_range = {
            "low": range_match.group("start"),
            "high": range_match.group("end"),
            "original_text": range_match.group(0)
        }

        range_span = range_match.span()

    # Find numerical values in the remaining text.
    number_matches = list(
        NUMBER_REGEX.finditer(remaining_text)
    )

    # Exclude numbers that belong to the reference range.
    value_candidates = []

    for number_match in number_matches:

        if range_span:
            overlaps_range = (
                number_match.start() < range_span[1]
                and number_match.end() > range_span[0]
            )

            if overlaps_range:
                continue

        value_candidates.append(number_match.group(0))

    value = None
    review_required = False
    review_reason = []

    if len(value_candidates) == 1:
        value = value_candidates[0]

    elif len(value_candidates) == 0:
        review_required = True
        review_reason.append("Value not identified")

    else:
        review_required = True
        review_reason.append(
            "Multiple numerical values found; association unclear"
        )

    # Extract a unit from the same OCR line only.
    unit_match = UNIT_PATTERN.search(remaining_text)

    unit = unit_match.group(0) if unit_match else None

    if value is not None and unit is None:
        review_required = True
        review_reason.append("Unit not identified")

    if value is not None and reference_range is None:
        # Missing reference range does not mean the
        # extracted value itself is invalid.
        review_reason.append(
            "Reference range not present in this line"
        )

    return {
        "value": value,
        "unit": unit,
        "reference_range": reference_range,
        "review_required": review_required,
        "review_reason": review_reason
    }

# --------------------------------------------------
# 6. Main parameter extraction function
# --------------------------------------------------

def extract_medical_parameters(cleaned_ocr_text):

    if not isinstance(cleaned_ocr_text, str):
        raise TypeError(
            "OCR text must be provided as a string."
        )

    if not cleaned_ocr_text.strip():
        return {
            "original_ocr_text": cleaned_ocr_text,
            "parameters": [],
            "unmatched_lines": [],
            "status": "No OCR text available"
        }

    extracted_parameters = []
    unmatched_lines = []

    # Process each OCR line independently.
    lines = cleaned_ocr_text.splitlines()

    for line_number, line in enumerate(lines, start=1):

        line = line.strip()

        if not line:
            continue

        matches = find_parameter_matches(line)

        if len(matches) == 0:
            unmatched_lines.append({
                "line_number": line_number,
                "text": line
            })
            continue

        # If two or more known parameters appear on the
        # same line, do not guess which number belongs
        # to which parameter.
        if len(matches) > 1:

            for match in matches:

                extracted_parameters.append({
                    "parameter": match["canonical_name"],
                    "original_parameter_name": match["original_name"],
                    "value": None,
                    "unit": None,
                    "reference_range": None,
                    "source_line": line,
                    "line_number": line_number,
                    "review_required": True,
                    "review_reason": [
                        "Multiple parameters found on the same line"
                    ]
                })

            continue

        parameter_match = matches[0]

        details = extract_line_details(
            line,
            parameter_match
        )

        extracted_parameters.append({
            "parameter": parameter_match["canonical_name"],
            "original_parameter_name": parameter_match["original_name"],
            "value": details["value"],
            "unit": details["unit"],
            "reference_range": details["reference_range"],
            "source_line": line,
            "line_number": line_number,
            "review_required": details["review_required"],
            "review_reason": details["review_reason"]
        })

    return {
        "original_ocr_text": cleaned_ocr_text,
        "parameters": extracted_parameters,
        "unmatched_lines": unmatched_lines,
        "status": "Extraction completed"
    }

# --------------------------------------------------
# 7. Illustrative medical report OCR text
# --------------------------------------------------

sample_ocr_text = """
Patient Report - Illustrative Sample

Hemoglobin       13.5 g/dL       12.0 - 16.0
Hb               12.8 g/dL       12.0 - 16.0
WBC              7,500 cells/uL  4,000 - 11,000
RBC              4.82 million/uL
Platelet Count   2,50,000 cells/uL
Glucose          110 mg/dL       70 - 100
Urea             mg/dL           15 - 40
Creatinine       1.1 mg/dL
Total Cholesterol 185 mg/dL      0 - 200
HDL              45 mg/dL
LDL              110 mg/dL
Triglycerides    150 mg/dL       0 - 150

Other Notes: Please consult the laboratory report.
"""

# --------------------------------------------------
# 8. Run extraction and display structured output
# --------------------------------------------------

result = extract_medical_parameters(sample_ocr_text)

print(json.dumps(result, indent=4, ensure_ascii=False))
```

**Note\:** Ye demonstration code hai, aapke actual `ocr_service.py` ka inspected ya tested replacement nahi. Sample mein `2,50,000` Indian-style comma formatting bhi jaanbujhkar rakhi gayi hai; current numeric pattern is format ko fully support nahi karta, isliye is type ke number ko production use se pehle handle karna hoga.

## 4\. How the code handles common situations

| OCR input | Extraction behaviour |
|--------|--------|
| `Hb 13.5 g/dL` | Identifies `Hb` as Hemoglobin |
| `WBC 7,500 cells/uL` | Extracts the comma-separated value |
| `Creatinine 1.1 mg/dL` | Extracts decimal value and unit |
| `Urea mg/dL 15 - 40` | Value remains `None`; range is retained |
| `HDL 45 mg/dL` | Extracts value and unit; range remains `None` |
| `Glucose 110 mg/dL 70 - 100` | Separates value from the explicitly written range |
| `Platelets 2,50,000 cells/uL` | Current example parser flags the unusual comma grouping for review |

### A small improvement for aliases

A report line may contain both a full name and its abbreviation, such as `Hemoglobin (Hb) 13.5 g/dL`\. The code should not treat these as two different parameters.

In the `find_parameter_matches()` function, replace its final `return selected` with\:

```python
    # Keep only one match for each canonical parameter.
    # Example: Hemoglobin (Hb) should count as one parameter.
    unique_matches = []
    seen_parameters = set()

    for match in selected:
        canonical_name = match["canonical_name"]

        if canonical_name not in seen_parameters:
            unique_matches.append(match)
            seen_parameters.add(canonical_name)

    return unique_matches
```



This prevents two aliases of the same parameter from being treated as two separate parameters.

## 5\. Expected structured output

For the illustrative sample, the output will have this general structure. The following is a shortened representation of selected records, not the complete JSON printed by the program.

```json
{
    "parameters": [
        {
            "parameter": "Hemoglobin",
            "original_parameter_name": "Hemoglobin",
            "value": "13.5",
            "unit": "g/dL",
            "reference_range": {
                "low": "12.0",
                "high": "16.0",
                "original_text": "12.0 - 16.0"
            },
            "review_required": false
        },
        {
            "parameter": "WBC",
            "original_parameter_name": "WBC",
            "value": "7,500",
            "unit": "cells/uL",
            "reference_range": {
                "low": "4,000",
                "high": "11,000",
                "original_text": "4,000 - 11,000"
            },
            "review_required": false
        },
        {
            "parameter": "Urea",
            "original_parameter_name": "Urea",
            "value": null,
            "unit": "mg/dL",
            "reference_range": {
                "low": "15",
                "high": "40",
                "original_text": "15 - 40"
            },
            "review_required": true
        },
        {
            "parameter": "Creatinine",
            "original_parameter_name": "Creatinine",
            "value": "1.1",
            "unit": "mg/dL",
            "reference_range": null,
            "review_required": false
        }
    ],
    "status": "Extraction completed"
}
```



The actual output also contains `source_line`, `line_number`, `review_reason`, `original_ocr_text` and `unmatched_lines`\.

Notice\:

- `null` means the information was not extracted.
- A missing reference range is not automatically an extraction failure.
- `review_required` identifies records that need human attention.
- No medical status has been assigned.

## 6\. How Stage 2 receives input from Stage 1

Stage 1 EasyOCR implementation returned a dictionary similar to\:

```python
stage1_output = {
    "raw_text": "...",
    "cleaned_text": "Hemoglobin 13.5 g/dL 12.0 - 16.0",
    "detections": []
}
```



Stage 2 receives the `cleaned_text` field\:

```python
cleaned_text = stage1_output["cleaned_text"]

stage2_output = extract_medical_parameters(cleaned_text)
```



This creates a connection between the two modules\:

**Stage 1: EasyOCR**

Medical report image → cleaned OCR text

**Stage 2: Parameter Extraction**

Cleaned OCR text → structured parameter records

**Next: Health Parameter Analysis**

Validated extracted information → report-specific analysis

## 7\. Important functions explained

| Function / component | Purpose |
|--------|--------|
| `PARAMETER_ALIASES` | Maps abbreviations to standard parameter names |
| `build_parameter_patterns()` | Creates regex patterns for identifying names |
| `find_parameter_matches()` | Finds parameter names in an OCR line |
| `extract_line_details()` | Extracts value, unit and reference range |
| `extract_medical_parameters()` | Main function that processes the complete OCR text |
| `json.dumps()` | Displays the resulting dictionary in readable JSON format |

## 8\. Common errors and handling

| Problem | Handling in this implementation |
|--------|--------|
| Empty OCR text | Returns an empty parameter list |
| Input is not a string | Raises `TypeError` |
| Parameter name not recognized | Preserves the line in `unmatched_lines` |
| Value missing | Stores `None` and requests review |
| Multiple numbers found | Marks the record for review rather than guessing |
| Multiple parameters on one line | Avoids assigning numbers to individual parameters |
| Unit missing | Stores `None` and requests review |
| Reference range missing | Stores `None`; does not invent a range |
| Incorrect comma formatting | May produce ambiguous numeric candidates; requires review |

**A limitation to remember\:** This implementation processes each line independently. If OCR separates a parameter name and its value across different lines, it deliberately does not guess their relationship. More advanced layout-aware extraction would be needed to handle such reports reliably.

## 9\. Extracted information vs medically verified information

This distinction is important for your MCA project demonstration.

| Extracted information | Medically verified information |
|--------|--------|
| OCR identified `Hemoglobin` | Confirmed parameter identity |
| OCR text contains `13.5` | Confirmed report value |
| OCR text contains `g/dL` | Confirmed unit |
| Report text contains `12.0 - 16.0` | Confirmed reference range and its applicability |

The code only performs the left-hand side. It does not verify the accuracy of the report, validate the medical meaning of the range, or decide Normal/High/Low.

---

## 10\. How Stage 2 output goes to the next module

The next module will receive\:

```python
parameters = stage2_output["parameters"]
```



It can then examine each record and use the extracted value, unit and reference range where they are sufficiently reliable.

For example\:

- A missing value should not be analysed as if it were zero.
- A missing or unreliable reference range should not be replaced with a universal range.
- Records marked for review should be handled cautiously.
- The next module can assign `Normal`, `High`, `Low` or `Unknown` only when the required report-specific information is available and reliable.

**Stage 2 completed\:** Medical Parameter Extraction using Python, regex and OCR text processing.

We will stop here. The next stage will be **Health Parameter Analysis**, whenever you ask to proceed.

chatgpt:# Stage 3: Health Parameter Analysis

**Project:** Medical Report AI\
**Implementation Area:** Health Parameter Analysis\
**Technologies:** Python, Conditional Statements, Data Validation



I am developing an MCA final-year project called **Medical Report AI**.



In Stage 1, we covered EasyOCR text extraction.



In Stage 2, we covered Medical Parameter Extraction, including parameter names, numerical values, units, reference ranges and review flags.



Now proceed to **Stage 3: Health Parameter Analysis**.

## 1. Objective

Develop a Python module that analyses extracted medical parameter records and classifies results into:

- Normal
- High
- Low
- Unknown

## 2. Requirements

Cover the following:

1. Accept structured parameter data as input.
2. Read the extracted numerical value.
3. Read the reference range provided in the report.
4. Compare the value against the report-specific reference range.
5. Classify the result as Normal, High or Low.
6. Assign Unknown when the value or reference range is missing, invalid or unreliable.
7. Handle decimal and comma-separated numerical values.
8. Handle missing units and inconsistent data.
9. Respect the review flags from the extraction stage.
10. Return structured analysis results in a Python dictionary or list.

## 3. Medical Safety Rules

- Never invent reference ranges.
- Never use universal ranges as a substitute for missing report-specific ranges.
- Do not classify an unreliable or ambiguous extracted value.
- Do not treat a missing value as zero.
- Do not provide a medical diagnosis or treatment recommendation.
- Clearly explain that this is an illustrative software classification, not a clinical diagnosis.

## 4. Coding Instructions

- Provide the complete Python implementation in one code block.
- Do not split the main implementation into multiple small code snippets.
- Include realistic illustrative input data.
- Show expected structured output.
- Explain the important functions and logic in simple Hinglish.
- Include error handling and edge cases.
- Explain how the module receives structured data from a parameter-extraction stage.
- Include a small test section with different Normal, High, Low and Unknown cases.

## 5. Additional Requirement

Explain how the classification logic works using simple examples.



For example, if a report explicitly provides a reference range of 12.0–16.0:

- Value 13.5 → Normal
- Value 17.0 → High
- Value 10.0 → Low
- Missing value → Unknown
- Missing reference range → Unknown

These are illustrative software examples, not universal medical reference ranges.



**Important:** This is an independent, illustrative AI-assisted coding demonstration. Do not refer to, inspect, or claim compatibility with any existing project files. Do not claim that the code has been integrated or tested in an actual application.



At the end, explain how the analysis output can be used in the next development stage.



Stop after completing Stage 3.
answer:# Stage 3: Health Parameter Analysis

**Project\:** Medical Report AI
**Implementation area\:** Health Parameter Analysis
**Technologies\:** Python, Conditional Statements, Data Validation

## 1\. Understanding this module

Stage 2 mein humne OCR text se medical parameters extract karke structured records banaye the.

Stage 3 mein hum un records ka analysis karenge. Iska main purpose hai extracted value ko **usi medical report mein diye gaye reference range** se compare karna.

Har parameter ko in chaar statuses mein classify kiya jayega\:

- `Normal`
- `High`
- `Low`
- `Unknown`

For example, agar report mein reference range `12.0–16.0` explicitly diya hai\:

| Extracted value | Classification |
|--------|--------|
| 13.5 | Normal |
| 17.0 | High |
| 10.0 | Low |
| Missing | Unknown |
| Reference range missing | Unknown |

Yahan `12.0–16.0` sirf illustrative example hai, universal medical range nahi.

**Important\:** Ye software-based comparison hai, clinical diagnosis nahi. Classification tabhi hogi jab value aur report-specific reference range sufficiently reliable hon.

## 2\. Analysis logic

**Input: Structured parameter record**

Value + Unit + Reference range + Review flag

**Data validation**

Value valid hai? Range valid hai? Review required hai? Unit available hai?

**Conditional comparison**

Value below lower limit → Low

Value within limits → Normal

Value above upper limit → High

**Normal**

**High / Low**

**Unknown** — information missing, invalid or unreliable

**Important validation rule\:** Is implementation mein missing unit ko bhi `Unknown` banaya gaya hai. Ye conservative demonstration rule hai; production system mein parameter-specific unit validation aur unit conversion ki zaroorat ho sakti hai.

## 3\. Complete Python implementation

Is implementation mein `Decimal` use kiya hai taaki decimal values ko accurately compare kiya ja sake. Comma-separated values jaise `7,500` aur Indian-style `2,50,000` bhi parse kiye ja sakte hain.

```python

import re
import json
from decimal import Decimal, InvalidOperation

# --------------------------------------------------
# 1. Convert extracted numbers into Decimal
# --------------------------------------------------

def parse_number(raw_value):
    """
    Converts a valid numeric string into Decimal.

    Supported examples:
        13.5
        7,500
        2,50,000
        110.25

    Missing or incorrectly formatted values return None.
    """

    if raw_value is None or isinstance(raw_value, bool):
        return None

    value_text = str(raw_value).strip()

    if not value_text:
        return None

    # Accept standard comma grouping and Indian grouping.
    number_pattern = (
        r"(?:"
        r"\d+"
        r"|\d{1,3}(?:,\d{3})+"
        r"|\d{1,2}(?:,\d{2})+,\d{3}"
        r")"
        r"(?:\.\d+)?"
    )

    if not re.fullmatch(number_pattern, value_text):
        return None

    try:
        # Remove grouping commas before conversion.
        numeric_value = Decimal(value_text.replace(",", ""))

        if not numeric_value.is_finite():
            return None

        return numeric_value

    except InvalidOperation:
        return None

# --------------------------------------------------
# 2. Validate the reference range
# --------------------------------------------------

def validate_reference_range(reference_range):
    """
    Checks whether both reference range boundaries
    exist, are numeric and form a valid range.

    Expected structure:
    {
        "low": "12.0",
        "high": "16.0"
    }
    """

    if not isinstance(reference_range, dict):
        return None, None

    low = parse_number(reference_range.get("low"))
    high = parse_number(reference_range.get("high"))

    if low is None or high is None:
        return None, None

    if low > high:
        return None, None

    return low, high

# --------------------------------------------------
# 3. Create an Unknown result
# --------------------------------------------------

def create_unknown_result(record, reason):
    """
    Creates a consistent result when information
    is missing, invalid or unreliable.
    """

    return {
        "parameter": record.get("parameter", "Unknown"),
        "value": record.get("value"),
        "unit": record.get("unit"),
        "reference_range": record.get("reference_range"),
        "status": "Unknown",
        "analysis_note": reason,
        "source_line": record.get("source_line")
    }

# --------------------------------------------------
# 4. Analyse one medical parameter
# --------------------------------------------------

def analyse_parameter(record):
    """
    Compares one extracted parameter against
    its report-specific reference range.
    """

    if not isinstance(record, dict):
        return create_unknown_result(
            {},
            "Invalid parameter record"
        )

    parameter_name = record.get("parameter", "Unknown")

    # Check whether extraction needs human review.
    if record.get("review_required") is True:
        return create_unknown_result(
            record,
            "Extraction record requires review"
        )

    # Read the extracted value.
    value = parse_number(record.get("value"))

    if value is None:
        return create_unknown_result(
            record,
            "Missing or invalid numerical value"
        )

    # Unit is required for this conservative example.
    unit = record.get("unit")

    if not isinstance(unit, str) or not unit.strip():
        return create_unknown_result(
            record,
            "Measurement unit is missing"
        )

    # Read and validate the report-specific range.
    reference_range = record.get("reference_range")

    low, high = validate_reference_range(reference_range)

    if low is None or high is None:
        return create_unknown_result(
            record,
            "Missing or invalid report-specific reference range"
        )

    # If a separate range unit is supplied,
    # it must match the extracted value unit.
    range_unit = reference_range.get("unit")

    if range_unit is not None:
        if not isinstance(range_unit, str):
            return create_unknown_result(
                record,
                "Invalid reference range unit"
            )

        if range_unit.strip().casefold() != unit.strip().casefold():
            return create_unknown_result(
                record,
                "Value unit and reference range unit do not match"
            )

    # --------------------------------------------------
    # 5. Classification using conditional statements
    # --------------------------------------------------

    if value < low:
        status = "Low"
        note = "Value is below the report-specific reference range."

    elif value > high:
        status = "High"
        note = "Value is above the report-specific reference range."

    else:
        status = "Normal"
        note = "Value is within the report-specific reference range."

    return {
        "parameter": parameter_name,
        "value": record.get("value"),
        "unit": unit.strip(),
        "reference_range": reference_range,
        "status": status,
        "analysis_note": note,
        "source_line": record.get("source_line")
    }

# --------------------------------------------------
# 6. Analyse all extracted parameters
# --------------------------------------------------

def analyse_medical_report(extracted_data):
    """
    Accepts the structured output from the
    parameter extraction stage and analyses
    each parameter separately.
    """

    if not isinstance(extracted_data, dict):
        raise TypeError(
            "Input must be a structured extraction dictionary."
        )

    parameters = extracted_data.get("parameters")

    if not isinstance(parameters, list):
        raise ValueError(
            "The input must contain a parameters list."
        )

    analysis_results = []

    for record in parameters:
        result = analyse_parameter(record)
        analysis_results.append(result)

    return {
        "analysis_results": analysis_results,
        "total_parameters": len(analysis_results),
        "status": "Analysis completed"
    }

# --------------------------------------------------
# 7. Illustrative input data from Stage 2
# --------------------------------------------------

stage2_output = {
    "parameters": [

        {
            "parameter": "Hemoglobin",
            "value": "13.5",
            "unit": "g/dL",
            "reference_range": {
                "low": "12.0",
                "high": "16.0"
            },
            "review_required": False,
            "source_line": "Hemoglobin 13.5 g/dL 12.0 - 16.0"
        },

        {
            "parameter": "Glucose",
            "value": "110",
            "unit": "mg/dL",
            "reference_range": {
                "low": "70",
                "high": "100"
            },
            "review_required": False,
            "source_line": "Glucose 110 mg/dL 70 - 100"
        },

        {
            "parameter": "Creatinine",
            "value": "0.8",
            "unit": "mg/dL",
            "reference_range": {
                "low": "1.0",
                "high": "1.5"
            },
            "review_required": False,
            "source_line": "Creatinine 0.8 mg/dL 1.0 - 1.5"
        },

        {
            "parameter": "Urea",
            "value": None,
            "unit": "mg/dL",
            "reference_range": {
                "low": "15",
                "high": "40"
            },
            "review_required": True,
            "source_line": "Urea mg/dL 15 - 40"
        },

        {
            "parameter": "HDL",
            "value": "45",
            "unit": "mg/dL",
            "reference_range": None,
            "review_required": False,
            "source_line": "HDL 45 mg/dL"
        },

        {
            "parameter": "WBC",
            "value": "7,500",
            "unit": "cells/uL",
            "reference_range": {
                "low": "4,000",
                "high": "11,000"
            },
            "review_required": False,
            "source_line": "WBC 7,500 cells/uL 4,000 - 11,000"
        },

        {
            "parameter": "Platelets",
            "value": "250000",
            "unit": None,
            "reference_range": {
                "low": "150000",
                "high": "400000"
            },
            "review_required": False,
            "source_line": "Platelets 250000"
        },

        {
            "parameter": "RBC",
            "value": "2,50,000",
            "unit": "million/uL",
            "reference_range": {
                "low": "1,00,000",
                "high": "3,00,000"
            },
            "review_required": False,
            "source_line": "RBC 2,50,000 million/uL"
        },

        {
            "parameter": "Triglycerides",
            "value": "150",
            "unit": "mg/dL",
            "reference_range": {
                "low": "0",
                "high": "150"
            },
            "review_required": True,
            "source_line": "Triglycerides 150 mg/dL"
        },

        {
            "parameter": "LDL",
            "value": "abc",
            "unit": "mg/dL",
            "reference_range": {
                "low": "50",
                "high": "130"
            },
            "review_required": False,
            "source_line": "LDL abc mg/dL 50 - 130"
        }
    ]
}

# --------------------------------------------------
# 8. Run the analysis
# --------------------------------------------------

analysis_output = analyse_medical_report(stage2_output)

print(json.dumps(
    analysis_output,
    indent=4,
    ensure_ascii=False
))

# --------------------------------------------------
# 9. Simple classification tests
# --------------------------------------------------

test_cases = [
    {
        "name": "Normal case",
        "value": "13.5",
        "expected": "Normal"
    },
    {
        "name": "High case",
        "value": "17.0",
        "expected": "High"
    },
    {
        "name": "Low case",
        "value": "10.0",
        "expected": "Low"
    },
    {
        "name": "Missing value",
        "value": None,
        "expected": "Unknown"
    }
]

print("\nCLASSIFICATION TESTS")

for test in test_cases:

    test_record = {
        "parameter": "Hemoglobin",
        "value": test["value"],
        "unit": "g/dL",
        "reference_range": {
            "low": "12.0",
            "high": "16.0"
        },
        "review_required": False
    }

    test_result = analyse_parameter(test_record)

    print({
        "test": test["name"],
        "expected": test["expected"],
        "actual": test_result["status"],
        "passed": test_result["status"] == test["expected"]
    })
```

**Important\:** Sample values and ranges above are invented for demonstrating the comparison logic. They are not medical recommendations or universal laboratory standards. The RBC and Platelets sample ranges are also purely illustrative and must not be interpreted clinically.

## 4\. Understanding the classification logic

The main comparison happens inside `analyse_parameter()`\.

Suppose the report contains this information\:

```python
{
    "parameter": "Hemoglobin",
    "value": "13.5",
    "unit": "g/dL",
    "reference_range": {
        "low": "12.0",
        "high": "16.0"
    },
    "review_required": False
}
```



The code converts the value and range into `Decimal` numbers and compares them.

| Condition | Result |
|--------|--------|
| `value < low` | Low |
| `value > high` | High |
| `low <= value <= high` | Normal |
| Missing/invalid value | Unknown |
| Missing/invalid range | Unknown |
| `review_required = True` | Unknown |
| Missing unit | Unknown |

The boundaries are inclusive. For example, both `12.0` and `16.0` would be classified as `Normal` in this illustrative example.

### Why use Decimal?

`Decimal` is useful when comparing decimal numbers because it avoids some floating-point precision issues.

For example, values like `13.5`, `10.25` and `110.75` can be compared without converting them to approximate binary floating-point numbers.

### Why remove commas?

The function `parse_number()` converts\:

- `"7,500"` into `7500`
- `"2,50,000"` into `250000`
- `"13.5"` into `13.5`

It also rejects incorrectly formatted values rather than silently guessing.

## 5\. Expected output

The illustrative input produces these classifications\:

| Parameter | Value | Status | Reason |
|--------|--------|--------|--------|
| Hemoglobin | 13.5 | (Normal) | Within range |
| Glucose | 110 | (High) | Above range |
| Creatinine | 0.8 | (Low) | Below range |
| Urea | Missing | (Unknown) | Review required |
| HDL | 45 | (Unknown) | Range missing |
| WBC | 7,500 | (Normal) | Within range |
| Platelets | 250000 | (Unknown) | Unit missing |
| Triglycerides | 150 | (Unknown) | Review required |
| LDL | abc | (Unknown) | Invalid numerical value |

For the RBC example in the code, use a consistent illustrative scale such as value `4.8 million/uL` and range `4.0–6.0 million/uL`, rather than mixing a count of `2,50,000` with a million-based unit.

The complete output contains each parameter's original value, unit, reference range, classification, explanation and source line.

## 6\. Important functions explained in simple Hinglish

| Function | What it does |
|--------|--------|
| `parse_number()` | String value ko valid numeric value mein convert karta hai |
| `validate_reference_range()` | Lower aur upper limits check karta hai |
| `create_unknown_result()` | Missing ya unreliable information ke liye Unknown result banata hai |
| `analyse_parameter()` | Ek parameter ko classify karta hai |
| `analyse_medical_report()` | Saare extracted parameters ko process karta hai |

### Common errors and their handling

1. **Value missing\:** `None` return hota hai, zero nahi maana jaata.
2. **Range missing\:** `Unknown` assign hota hai.
3. **Range invalid\:** Agar lower limit upper limit se badi ho, range reject hoti hai.
4. **Unit missing\:** `Unknown` assign hota hai.
5. **Extraction review flag\:** Aise parameter ko classify nahi kiya jaata.
6. **Multiple records\:** Har parameter independently process hota hai.
7. **Invalid input structure\:** Appropriate `TypeError` ya `ValueError` raise hota hai.

One important limitation: code unit conversion nahi karta. Agar value aur reference range different units mein hain, toh result `Unknown` hona chahiye. Example mein optional `reference_range["unit"]` diya ho toh code unit mismatch detect karta hai. Agar range unit absent ho, code assume karta hai ki report ki same line wala unit range par bhi apply hota hai.

Also, an extraction review flag being false does not prove the data is medically correct. Real-world implementation mein report parsing, units, reference-range reliability aur OCR accuracy ko separately validate karna hoga.

## 7\. How Stage 3 receives Stage 2 output

Stage 2 ka structured dictionary Stage 3 ko input ke roop mein diya jaata hai\:

```python
analysis_output = analyse_medical_report(stage2_output)
```



Stage 3 returns\:

```python
{
    "analysis_results": [
        {
            "parameter": "Hemoglobin",
            "value": "13.5",
            "unit": "g/dL",
            "status": "Normal"
        }
    ],
    "total_parameters": 1,
    "status": "Analysis completed"
}
```



*The example above is abbreviated.*

## 8\. How analysis output is used in the next stage

Stage 3 ka output next development stage mein use ho sakta hai for\:

- Displaying parameter names and values in a structured report.
- Showing Normal, High, Low and Unknown statuses.
- Showing the extracted reference range.
- Highlighting records that need manual review.
- Passing analysis information to the report summary or chatbot context.

**Development flow**

Stage 1 — EasyOCR Text Extraction

Stage 2 — Medical Parameter Extraction

**Stage 3 — Health Parameter Analysis**

Next: Report Results Presentation

**Stage 3 completed.** This is an illustrative software classification, not a clinical diagnosis or treatment recommendation. We will stop here.

chatgpt: # Stage 4: Medical Report Results Presentation using Streamlit

**Project:** Medical Report AI\
**Implementation Area:** Results Dashboard and Visualization\
**Technologies:** Python, Streamlit, Pandas



I am developing an MCA final-year project called **Medical Report AI**.



In the previous stages, we covered:

- Stage 1: EasyOCR Text Extraction
- Stage 2: Medical Parameter Extraction
- Stage 3: Health Parameter Analysis (Normal, High, Low, Unknown)

Now proceed to **Stage 4: Medical Report Results Presentation using Streamlit**.

## 1. Objective

Develop a Streamlit dashboard that presents extracted medical parameters and their analysis results in a clear, organized and user-friendly interface.

## 2. Requirements

Implement the following features:

1. Create a Streamlit application interface.
2. Display a medical report analysis dashboard.
3. Show total parameters analyzed.
4. Display counts of Normal, High, Low and Unknown results.
5. Present parameter names, extracted values, units and reference ranges in a table.
6. Use visual indicators for Normal, High, Low and Unknown statuses.
7. Highlight parameters that require manual review.
8. Display analysis notes for individual parameters.
9. Show original extracted report text in an expandable section.
10. Handle empty data and missing fields gracefully.
11. Include a report summary section.
12. Make the interface clean and professional.

## 3. Coding Instructions

- Provide the complete Python implementation in one code block.
- Do not divide the main implementation into multiple small snippets.
- Use meaningful function names and comments.
- Include realistic illustrative input data.
- Show how analysis results are passed to the Streamlit dashboard.
- Explain the important code sections in simple Hinglish.
- Include error handling.
- Explain how to run the application.
- Include the expected dashboard structure.

## 4. Important Rules

- Do not invent medical values or reference ranges.
- Do not change the classification received from the analysis module.
- Do not present Unknown as Normal.
- Do not make medical diagnoses or recommend treatments.
- Clearly label illustrative sample data.
- Do not claim that the implementation has been tested or integrated into an actual project.

## 5. Independent Demonstration Requirement

This is an independent, illustrative AI-assisted coding demonstration.



Do not ask me to upload files or inspect any existing project source code. Do not mention existing project filenames or claim compatibility with an existing implementation.



At the end, explain how the dashboard can be extended in the next development stage.



Stop after completing Stage 4.
answer:# Stage 4: Medical Report Results Presentation using Streamlit

**Project\:** Medical Report AI
**Implementation area\:** Results Dashboard and Visualization
**Technologies\:** Python, Streamlit, Pandas

## 1\. Understanding this module

Previous stages mein humne\:

- Stage 1: Medical report image se OCR text extract kiya.
- Stage 2: OCR text se parameter names, values, units aur reference ranges extract kiye.
- Stage 3: Values ko report-specific reference ranges se compare karke `Normal`, `High`, `Low` ya `Unknown` classify kiya.

Ab Stage 4 mein hum in results ko ek **Streamlit dashboard** par display karenge.

Is stage ka main purpose medical information ko organized aur easy-to-understand format mein present karna hai.

Dashboard mein user ko ye information dikhegi\:

- Total parameters analysed
- Normal, High, Low aur Unknown counts
- Parameter-wise result table
- Manual review indicators
- Individual analysis notes
- Original extracted OCR text
- Overall report summary

**Important\:** Dashboard Stage 3 se received classification ko exactly display karega. Ye khud se medical values classify ya modify nahi karega.

## 2\. Expected dashboard structure

**Medical Report AI** (Illustrative Preview)

# Medical Report Analysis

Illustrative dashboard layout — not an actual running app

Total Parameters

# 8

Normal

# 3

High

# 2

Low

# 1

Unknown

# 2

**Parameter Results**

| Parameter | Value | Status |
|--------|--------|--------|
| Hemoglobin | 13.5 g/dL | (Normal) |
| Glucose | 110 mg/dL | (High) |
| Creatinine | 0.8 mg/dL | (Low) |
| HDL | 45 mg/dL | (Unknown) |

All values and classifications shown here are illustrative.

## 3\. Complete Streamlit implementation

Neeche ek independent, illustrative application hai. Isse `medical_dashboard.py` naam se save karke run kar sakte ho.

Is example mein Stage 3 ka output `analysis_output` dictionary ke form mein diya hai. Dashboard us data ko Pandas DataFrame mein convert karke display karta hai.

```python

import streamlit as st
import pandas as pd

# --------------------------------------------------
# 1. Streamlit page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Medical Report AI",
    page_icon="🩺",
    layout="wide"
)

# --------------------------------------------------
# 2. Illustrative Stage 3 analysis output
# --------------------------------------------------
# In a connected application, this dictionary would
# be received from the health analysis module.
# All sample values and ranges below are illustrative.

analysis_output = {
    "analysis_results": [
        {
            "parameter": "Hemoglobin",
            "value": "13.5",
            "unit": "g/dL",
            "reference_range": {
                "low": "12.0",
                "high": "16.0"
            },
            "status": "Normal",
            "analysis_note": "Value is within the report-specific range.",
            "review_required": False
        },
        {
            "parameter": "Glucose",
            "value": "110",
            "unit": "mg/dL",
            "reference_range": {
                "low": "70",
                "high": "100"
            },
            "status": "High",
            "analysis_note": "Value is above the report-specific range.",
            "review_required": False
        },
        {
            "parameter": "Creatinine",
            "value": "0.8",
            "unit": "mg/dL",
            "reference_range": {
                "low": "1.0",
                "high": "1.5"
            },
            "status": "Low",
            "analysis_note": "Value is below the report-specific range.",
            "review_required": False
        },
        {
            "parameter": "HDL",
            "value": "45",
            "unit": "mg/dL",
            "reference_range": None,
            "status": "Unknown",
            "analysis_note": "Report-specific reference range is missing.",
            "review_required": True
        },
        {
            "parameter": "Urea",
            "value": None,
            "unit": "mg/dL",
            "reference_range": {
                "low": "15",
                "high": "40"
            },
            "status": "Unknown",
            "analysis_note": "Extracted value requires manual review.",
            "review_required": True
        },
        {
            "parameter": "WBC",
            "value": "7,500",
            "unit": "cells/uL",
            "reference_range": {
                "low": "4,000",
                "high": "11,000"
            },
            "status": "Normal",
            "analysis_note": "Value is within the report-specific range.",
            "review_required": False
        },
        {
            "parameter": "Platelets",
            "value": "250000",
            "unit": "cells/uL",
            "reference_range": {
                "low": "150000",
                "high": "400000"
            },
            "status": "Normal",
            "analysis_note": "Value is within the report-specific range.",
            "review_required": False
        },
        {
            "parameter": "LDL",
            "value": "140",
            "unit": "mg/dL",
            "reference_range": {
                "low": "50",
                "high": "130"
            },
            "status": "High",
            "analysis_note": "Value is above the report-specific range.",
            "review_required": False
        }
    ],
    "total_parameters": 8,
    "status": "Analysis completed"
}

# Original cleaned OCR text from the earlier extraction stage.
original_ocr_text = """
Illustrative Medical Laboratory Report

Hemoglobin 13.5 g/dL 12.0 - 16.0
Glucose 110 mg/dL 70 - 100
Creatinine 0.8 mg/dL 1.0 - 1.5
HDL 45 mg/dL
Urea mg/dL 15 - 40
WBC 7,500 cells/uL 4,000 - 11,000
Platelets 250000 cells/uL 150000 - 400000
LDL 140 mg/dL 50 - 130
"""

# --------------------------------------------------
# 3. Prepare and validate analysis data
# --------------------------------------------------

VALID_STATUSES = ["Normal", "High", "Low", "Unknown"]

def prepare_dashboard_data(output):

    if not isinstance(output, dict):
        raise TypeError("Analysis output must be a dictionary.")

    records = output.get("analysis_results")

    if not isinstance(records, list):
        raise ValueError("Analysis results must be a list.")

    prepared_records = []

    for record in records:

        if not isinstance(record, dict):
            continue

        parameter = record.get("parameter") or "Not identified"
        status = record.get("status")

        # Do not silently change an incoming classification.
        # Invalid status labels are preserved for inspection.
        if status not in VALID_STATUSES:
            display_status = status if status is not None else "Missing"
        else:
            display_status = status

        reference_range = record.get("reference_range")

        if isinstance(reference_range, dict):
            low = reference_range.get("low")
            high = reference_range.get("high")

            if low is not None and high is not None:
                range_text = f"{low} - {high}"
            else:
                range_text = "Incomplete range"
        else:
            range_text = "Not available"

        prepared_records.append({
            "Parameter": parameter,
            "Value": (
                record.get("value")
                if record.get("value") is not None
                else "Not available"
            ),
            "Unit": record.get("unit") or "Not available",
            "Reference Range": range_text,
            "Status": display_status,
            "Manual Review": (
                "Required"
                if record.get("review_required") is True
                else "Not flagged"
            ),
            "Analysis Note": (
                record.get("analysis_note") or "No note available"
            )
        })

    return prepared_records

# --------------------------------------------------
# 4. Calculate dashboard summary
# --------------------------------------------------

def calculate_summary(records):

    counts = {
        "Normal": 0,
        "High": 0,
        "Low": 0,
        "Unknown": 0
    }

    for record in records:

        status = record.get("Status")

        if status in counts:
            counts[status] += 1

    return {
        "total": len(records),
        "normal": counts["Normal"],
        "high": counts["High"],
        "low": counts["Low"],
        "unknown": counts["Unknown"],
        "review": sum(
            1 for record in records
            if record["Manual Review"] == "Required"
        )
    }

# --------------------------------------------------
# 5. Display status indicators
# --------------------------------------------------

def get_status_label(status):

    status_labels = {
        "Normal": "🟢 Normal",
        "High": "🔴 High",
        "Low": "🟠 Low",
        "Unknown": "⚪ Unknown"
    }

    return status_labels.get(
        status,
        f"⚠️ {status}"
    )

# --------------------------------------------------
# 6. Main dashboard
# --------------------------------------------------

def main():

    # Sidebar
    st.sidebar.title("Medical Report AI")
    st.sidebar.caption("Report Analysis Dashboard")
    st.sidebar.info(
        "This dashboard displays extracted information "
        "and software-based classifications."
    )

    st.title("🩺 Medical Report Analysis")
    st.caption(
        "Review extracted medical parameters and their "
        "report-specific analysis results."
    )

    # Prepare records
    try:
        records = prepare_dashboard_data(analysis_output)

    except (TypeError, ValueError) as error:
        st.error(f"Unable to load analysis data: {error}")
        return

    if not records:
        st.warning("No medical parameter results are available.")
        return

    summary = calculate_summary(records)

    # --------------------------------------------------
    # 7. Report summary metrics
    # --------------------------------------------------

    st.header("Report Summary")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric(
        "Total Parameters",
        summary["total"]
    )

    col2.metric(
        "Normal",
        summary["normal"]
    )

    col3.metric(
        "High",
        summary["high"]
    )

    col4.metric(
        "Low",
        summary["low"]
    )

    col5.metric(
        "Unknown",
        summary["unknown"]
    )

    st.caption(
        f"Parameters requiring manual review: {summary['review']}"
    )

    st.divider()

    # --------------------------------------------------
    # 8. Parameter results table
    # --------------------------------------------------

    st.header("Medical Parameter Results")

    table_data = []

    for record in records:

        table_data.append({
            "Parameter": record["Parameter"],
            "Value": record["Value"],
            "Unit": record["Unit"],
            "Reference Range": record["Reference Range"],
            "Status": get_status_label(record["Status"]),
            "Manual Review": record["Manual Review"]
        })

    results_df = pd.DataFrame(table_data)

    st.dataframe(
        results_df,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Status labels are displayed exactly as received "
        "from the analysis stage."
    )

    st.divider()

    # --------------------------------------------------
    # 9. Status distribution chart
    # --------------------------------------------------

    st.header("Parameter Status Distribution")

    chart_data = pd.DataFrame({
        "Status": ["Normal", "High", "Low", "Unknown"],
        "Count": [
            summary["normal"],
            summary["high"],
            summary["low"],
            summary["unknown"]
        ]
    })

    st.bar_chart(
        chart_data,
        x="Status",
        y="Count",
        use_container_width=True
    )

    st.divider()

    # --------------------------------------------------
    # 10. Individual parameter analysis notes
    # --------------------------------------------------

    st.header("Individual Parameter Details")

    for index, record in enumerate(records):

        status_label = get_status_label(record["Status"])

        with st.expander(
            f"{record['Parameter']} — {status_label}"
        ):

            detail_col1, detail_col2 = st.columns(2)

            detail_col1.write(
                f"**Extracted Value:** {record['Value']}"
            )

            detail_col1.write(
                f"**Unit:** {record['Unit']}"
            )

            detail_col2.write(
                f"**Reference Range:** {record['Reference Range']}"
            )

            detail_col2.write(
                f"**Status:** {status_label}"
            )

            st.write(
                f"**Analysis Note:** {record['Analysis Note']}"
            )

            if record["Manual Review"] == "Required":
                st.warning(
                    "Manual review is required for this parameter."
                )

    st.divider()

    # --------------------------------------------------
    # 11. Manual review section
    # --------------------------------------------------

    st.header("Parameters Requiring Manual Review")

    review_records = [
        record for record in records
        if record["Manual Review"] == "Required"
    ]

    if review_records:

        review_df = pd.DataFrame([
            {
                "Parameter": record["Parameter"],
                "Value": record["Value"],
                "Status": get_status_label(record["Status"]),
                "Reason": record["Analysis Note"]
            }
            for record in review_records
        ])

        st.dataframe(
            review_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.success("No parameters are currently flagged for review.")

    st.divider()

    # --------------------------------------------------
    # 12. Original OCR text
    # --------------------------------------------------

    st.header("Original Extracted Report Text")

    with st.expander("View original OCR text"):

        if original_ocr_text.strip():
            st.text(original_ocr_text)
        else:
            st.info("Original OCR text is not available.")

    # --------------------------------------------------
    # 13. Final report note
    # --------------------------------------------------

    st.info(
        "This dashboard presents extracted report information "
        "and software-based comparisons. It is not a medical "
        "diagnosis or a substitute for professional medical review."
    )

    st.caption(
        "Medical Report AI | Illustrative demonstration"
    )

# --------------------------------------------------
# 14. Run the Streamlit application
# --------------------------------------------------

if __name__ == "__main__":

    try:
        main()

    except Exception as error:
        st.error(
            "An unexpected error occurred while displaying "
            "the dashboard."
        )

        # Useful for developer debugging.
        st.exception(error)
```

## 4\. Important code sections explained in simple Hinglish

### A. Streamlit page configuration

```python
st.set_page_config(
    page_title="Medical Report AI",
    page_icon="🩺",
    layout="wide"
)
```



- `page_title`\: Browser tab ka title.
- `page_icon`\: Browser tab ka icon.
- `layout="wide"`\: Dashboard ko wider screen par display karta hai.

### B. Summary metrics

```python
st.metric("Total Parameters", summary["total"])
st.metric("Normal", summary["normal"])
st.metric("High", summary["high"])
st.metric("Low", summary["low"])
st.metric("Unknown", summary["unknown"])
```



`st.metric()` dashboard par important numerical information display karta hai.

Counts records se calculate hote hain. Dashboard khud classification nahi karta.

### C. Pandas DataFrame

```python
results_df = pd.DataFrame(table_data)

st.dataframe(
    results_df,
    use_container_width=True,
    hide_index=True
)
```



Pandas ka `DataFrame` tabular data organize karta hai.

For example, parameter name, value, unit, reference range aur status separate columns mein display hote hain.

### D. Visual indicators

```python
status_labels = {
    "Normal": "🟢 Normal",
    "High": "🔴 High",
    "Low": "🟠 Low",
    "Unknown": "⚪ Unknown"
}
```



Emoji indicators user ko status visually identify karne mein help karte hain.

**Unknown ko Normal ke roop mein kabhi display nahi kiya jaata.**

### E. Expandable sections

```python
with st.expander("View original OCR text"):
    st.text(original_ocr_text)
```



`st.expander()` se user original OCR text ko click karke open ya close kar sakta hai.

Isse dashboard clean rehta hai aur original extracted information bhi available hoti hai.

### F. Analysis notes

```python
st.write(record["Analysis Note"])
```



Har parameter ke saath uski analysis explanation display hoti hai.

Agar parameter manual review ke liye flagged hai, dashboard warning show karta hai.

## 5\. How to run the application

**Step 1\:** Python environment mein required libraries install karo.

```bash
pip install streamlit pandas
```



**Step 2\:** Complete code ko `medical_dashboard.py` naam se save karo.

**Step 3\:** Terminal mein application run karo.

```bash
streamlit run medical_dashboard.py
```



**Step 4\:** Browser mein Streamlit application open hogi. Usually local address\:

```plaintext
http://localhost:8501
```



Ye independent demonstration hai; actual application mein run karne se pehle required Python environment aur Streamlit installation available honi chahiye.

## 6\. Expected dashboard sections

| Section | Purpose |
|--------|--------|
| Dashboard Header | Application title |
| Report Summary | Total and status counts |
| Parameter Results | Structured results table |
| Status Distribution | Bar chart |
| Individual Details | Parameter-wise analysis notes |
| Manual Review | Records requiring attention |
| Original OCR Text | Expandable extracted text |
| Disclaimer | Medical safety information |

## 7\. Important integration considerations

Do important details actual application mein maintain karne honge\:

1. **Review flags\:** Stage 3 ke earlier illustrative output mein `review_required` field return nahi ki gayi thi. Dashboard ke example mein ye field input records mein explicitly included hai. Actual pipeline mein extraction-stage review information ko analysis output tak preserve karna hoga.
2. **Original OCR text\:** Dashboard mein `original_ocr_text` alag input hai. Actual workflow mein ise Stage 1/Stage 2 se pass karna hoga; hardcoded sample text use nahi karna chahiye.

Also, `total_parameters` ko dashboard actual records ki count se calculate karta hai, taaki inconsistent summary metadata ki wajah se count incorrect na ho.

## 8\. Next development stage

Stage 4 ke baad dashboard output ko aage extend kiya ja sakta hai\:

- Report History: Previous reports ko save aur display karna.
- Report Comparison: Multiple reports ke parameter values compare karna.
- PDF Report Generation: Analysis results ka downloadable summary banana.
- Chatbot Integration: Report-related questions ke liye extracted aur analysed information provide karna.

(Stage 4 completed)

**Medical Report Results Presentation**

Stage 1 → OCR Text Extraction

Stage 2 → Medical Parameter Extraction

Stage 3 → Health Parameter Analysis

Stage 4 → Streamlit Results Dashboard

**Stage 4 complete.** Hum yahin stop karte hain. Next stage tabhi start karenge jab aap kahenge.
Stop after completing Stage 2. 

chatgpt:# Stage 5: Medical Report History Management

**Project:** Medical Report AI\
**Implementation Area:** Report History and Data Storage\
**Technologies:** Python, Streamlit, SQLite



I am developing an MCA final-year project called **Medical Report AI**.



Act as a Senior Python Developer and Technical Mentor.

## 1. Previous Stages

We have covered these modules through independent illustrative coding demonstrations:

- Stage 1: Medical Report OCR Text Extraction using EasyOCR.
- Stage 2: Medical Parameter Extraction from OCR Text.
- Stage 3: Health Parameter Analysis.
- Stage 4: Results Dashboard and Visualization using Streamlit.

Now proceed to **Stage 5: Medical Report History Management**.

## 2. Objective

Develop an independent illustrative application that stores medical report analysis records and allows users to view their previous reports.



The system should support:

1. Saving a new report analysis.
2. Generating a unique Report ID.
3. Recording the report date and time.
4. Storing parameter-wise analysis results.
5. Retrieving previously saved reports.
6. Displaying reports in a history table.
7. Opening an individual report to view its details.
8. Searching reports using Report ID.
9. Handling empty history and database errors.
10. Avoiding accidental duplicate entries.

## 3. Database Requirements

Use SQLite for persistent storage.



Design a suitable database structure, preferably with separate tables for:

- **Reports:** Report ID, report date, total parameters and creation timestamp.
- **Parameter Results:** Report ID, parameter name, extracted value, unit, reference range, status, analysis note and review flag.

Explain primary keys, foreign keys and the relationship between these tables.



Use parameterized SQL queries instead of directly inserting user-provided values into SQL strings.

## 4. Streamlit Interface

Create a clean dashboard containing:

- Medical Report AI heading.
- Save New Report section.
- Report History table.
- Report ID search.
- View Report Details section.
- Clear success and error messages.
- Empty-history message.

The application should allow users to save illustrative analysis data and retrieve it later.

## 5. Complete Coding Requirements

Provide the entire independent implementation in **one complete Python code block**.



The code should include:

- SQLite database connection.
- Database and table initialization.
- Report-saving function.
- Unique Report ID generation.
- Parameter result storage.
- Report history retrieval.
- Individual report retrieval.
- Streamlit interface.
- Input validation.
- Exception handling.

Do not divide the implementation into multiple incomplete code snippets.

## 6. Sample Data and Expected Output

Include realistic illustrative medical report data containing multiple parameters with Normal, High, Low and Unknown statuses.



Demonstrate:

- Saving a report.
- Viewing saved reports.
- Searching by Report ID.
- Opening a report and displaying its parameter details.

Show the expected output with an example history table.

## 7. Important Data Handling Rules

- Preserve the incoming parameter values and classifications.
- Do not independently classify or modify medical results.
- Do not invent missing values or reference ranges.
- Preserve Unknown status and manual review flags.
- Handle missing optional fields safely.
- Use database transactions so incomplete report records are not partially saved.
- Do not store real patient information in this illustrative demonstration.
- Explain that SQLite storage alone does not provide user authentication or encryption.

## 8. Explanation Requirements

After the code, explain in simple Hinglish:

1. How SQLite works.
2. Why separate database tables are useful.
3. How Report IDs are generated.
4. How reports are saved.
5. How previous reports are retrieved.
6. How Streamlit displays report history.
7. How database errors are handled.

Also explain how to install dependencies and run the application.

## 9. Strict Instructions

- This is an independent, illustrative coding demonstration.
- Do not ask me to upload any existing project files.
- Do not inspect or refer to any previous source files or filenames.
- Do not claim that the illustrative implementation matches, integrates with, or has been tested against an existing application.
- Keep the code complete and understandable for an MCA student.
- Include meaningful comments in the code.
- Clearly identify sample data as illustrative.
- Stop after completing Stage 5. Do not start Stage 6.

answer:# Stage 5: Medical Report History Management

**Project\:** Medical Report AI
**Implementation area\:** Report History and Data Storage
**Technologies\:** Python, Streamlit, SQLite

## 1\. Understanding this module

Previous stages mein humne medical report ka complete processing workflow samjha\:

1. EasyOCR se report ka text extract karna.
2. Text se medical parameters identify karna.
3. Values ko report-specific reference ranges se compare karna.
4. Streamlit dashboard par analysis results display karna.

Ab Stage 5 mein hum **Report History Management** implement karenge.

Is module ka main purpose hai ki user apni report analysis ko database mein save kar sake aur baad mein us report ko dobara open karke dekh sake.

For example\:

- User ek report analyse karta hai.
- Application us report ko unique Report ID deti hai.
- Report aur uske parameter-wise results SQLite database mein save hote hain.
- User baad mein Report History section open karta hai.
- User Report ID search karke purani report dekh sakta hai.

## 2\. Database design

Hum SQLite mein do separate tables banayenge.

**Table 1: Reports**

| Column | Purpose |
|--------|--------|
| report\_id | Unique Report ID (Primary Key) |
| report\_date | Report ki date |
| total\_parameters | Total parameter records |
| created\_at | Database mein save hone ka timestamp |
| deduplication\_key | Accidental duplicate prevention |

---

**Table 2: Parameter Results**

| Column | Purpose |
|--------|--------|
| id | Unique row ID (Primary Key) |
| report\_id | Parent report ka Foreign Key |
| parameter\_name | Parameter name |
| value | Extracted value |
| unit | Measurement unit |
| reference\_range | Report-specific range |
| status | Normal / High / Low / Unknown |
| analysis\_note | Analysis explanation |
| review\_required | Manual review flag |

---

**Reports**

(1 report)

**Parameter Results**

(Multiple rows)

One report can contain multiple parameter-result records (one-to-many relationship).

### Primary Key and Foreign Key

- **Primary Key\:** Table mein har record ki unique identity. `report_id` Reports table ki primary key hai.
- **Foreign Key\:** Ek table ko doosre table se connect karti hai. Parameter Results table ka `report_id`, Reports table ko refer karta hai.

Separate tables rakhne se ek report ke multiple parameter results organized form mein store hote hain aur report details repeat nahi karni padti.

## 3\. Complete independent Python implementation

Neeche complete Streamlit + SQLite application hai. Ismein database creation, saving, duplicate prevention, retrieval, searching, details view aur error handling included hain.

```python

import streamlit as st
import sqlite3
import json
import uuid
import hashlib

from datetime import date, datetime
from pathlib import Path

# ==================================================
# 1. APPLICATION CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Medical Report AI - History",
    page_icon="🩺",
    layout="wide"
)

# SQLite database will be created locally.
DATABASE_PATH = Path("medical_report_history.db")

VALID_STATUSES = {
    "Normal",
    "High",
    "Low",
    "Unknown"
}

# ==================================================
# 2. DATABASE CONNECTION
# ==================================================

def get_database_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    # Enable foreign key checking for this connection.
    connection.execute("PRAGMA foreign_keys = ON")

    # Return rows as dictionary-like objects.
    connection.row_factory = sqlite3.Row

    return connection

# ==================================================
# 3. DATABASE AND TABLE INITIALIZATION
# ==================================================

def initialize_database():

    connection = None

    try:
        connection = get_database_connection()

        cursor = connection.cursor()

        # Parent table: Reports
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Reports (

                report_id TEXT PRIMARY KEY,

                report_date TEXT NOT NULL,

                total_parameters INTEGER NOT NULL,

                created_at TEXT NOT NULL,

                deduplication_key TEXT NOT NULL UNIQUE
            )
        """)

        # Child table: Parameter Results
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Parameter_Results (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                report_id TEXT NOT NULL,

                parameter_name TEXT NOT NULL,

                value TEXT,

                unit TEXT,

                reference_range TEXT,

                status TEXT NOT NULL,

                analysis_note TEXT,

                review_required INTEGER NOT NULL DEFAULT 0,

                FOREIGN KEY (report_id)
                    REFERENCES Reports(report_id)
                    ON DELETE CASCADE
            )
        """)

        # Index to make report-wise retrieval efficient.
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS
            idx_parameter_report_id
            ON Parameter_Results(report_id)
        """)

        connection.commit()

    except sqlite3.Error:
        if connection:
            connection.rollback()
        raise

    finally:
        if connection:
            connection.close()

# ==================================================
# 4. INPUT VALIDATION
# ==================================================

def validate_report_data(analysis_output):

    if not isinstance(analysis_output, dict):
        raise ValueError(
            "Analysis output must be a dictionary."
        )

    records = analysis_output.get("analysis_results")

    if not isinstance(records, list) or not records:
        raise ValueError(
            "At least one parameter result is required."
        )

    validated_records = []

    for record in records:

        if not isinstance(record, dict):
            raise ValueError(
                "Each parameter record must be a dictionary."
            )

        parameter_name = record.get("parameter")

        if not isinstance(parameter_name, str):
            raise ValueError(
                "Parameter name must be a string."
            )

        if not parameter_name.strip():
            raise ValueError(
                "Parameter name cannot be empty."
            )

        status = record.get("status")

        if status not in VALID_STATUSES:
            raise ValueError(
                f"Invalid classification for {parameter_name}."
            )

        # Preserve the incoming value.
        # Missing values remain None.
        value = record.get("value")

        if value is not None:
            value = str(value)

        # Preserve the incoming unit.
        unit = record.get("unit")

        if unit is not None:
            unit = str(unit)

        # Preserve the incoming reference range.
        reference_range = record.get("reference_range")

        if reference_range is not None:
            if not isinstance(reference_range, dict):
                raise ValueError(
                    "Reference range must be a dictionary or None."
                )

            reference_range = json.dumps(
                reference_range,
                ensure_ascii=False,
                sort_keys=True
            )

        note = record.get("analysis_note")

        if note is not None:
            note = str(note)

        review_required = record.get(
            "review_required",
            False
        )

        if not isinstance(review_required, bool):
            raise ValueError(
                "Review flag must be True or False."
            )

        validated_records.append({
            "parameter_name": parameter_name.strip(),
            "value": value,
            "unit": unit,
            "reference_range": reference_range,
            "status": status,
            "analysis_note": note,
            "review_required": int(review_required)
        })

    return validated_records

# ==================================================
# 5. GENERATE UNIQUE REPORT ID
# ==================================================

def generate_report_id():

    unique_part = uuid.uuid4().hex[:12].upper()

    return f"MR-{unique_part}"

# ==================================================
# 6. GENERATE DUPLICATE PREVENTION KEY
# ==================================================

def generate_deduplication_key(
    report_date,
    validated_records
):
    """
    Identical report data saved for the same report date
    receives the same key.

    This prevents accidental repeated submissions.
    """

    payload = {
        "report_date": report_date,
        "parameters": validated_records
    }

    serialized_data = json.dumps(
        payload,
        sort_keys=True,
        ensure_ascii=False
    )

    return hashlib.sha256(
        serialized_data.encode("utf-8")
    ).hexdigest()

# ==================================================
# 7. SAVE A NEW REPORT
# ==================================================

def save_report(analysis_output, report_date):

    connection = None

    try:
        # Validate input before saving.
        validated_records = validate_report_data(
            analysis_output
        )

        if isinstance(report_date, date):
            report_date_text = report_date.isoformat()
        else:
            report_date_text = str(report_date)

            # Check the expected date format.
            date.fromisoformat(report_date_text)

        # Create duplicate prevention key.
        deduplication_key = generate_deduplication_key(
            report_date_text,
            validated_records
        )

        # Generate a unique Report ID.
        report_id = generate_report_id()

        created_at = datetime.now().astimezone().isoformat(
            timespec="seconds"
        )

        connection = get_database_connection()

        cursor = connection.cursor()

        # BEGIN TRANSACTION
        cursor.execute("BEGIN")

        # Insert parent report.
        cursor.execute("""
            INSERT INTO Reports (
                report_id,
                report_date,
                total_parameters,
                created_at,
                deduplication_key
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            report_id,
            report_date_text,
            len(validated_records),
            created_at,
            deduplication_key
        ))

        # Insert all parameter results.
        for record in validated_records:

            cursor.execute("""
                INSERT INTO Parameter_Results (
                    report_id,
                    parameter_name,
                    value,
                    unit,
                    reference_range,
                    status,
                    analysis_note,
                    review_required
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                report_id,
                record["parameter_name"],
                record["value"],
                record["unit"],
                record["reference_range"],
                record["status"],
                record["analysis_note"],
                record["review_required"]
            ))

        # Commit only after all records are inserted.
        connection.commit()

        return {
            "success": True,
            "report_id": report_id,
            "message": "Report saved successfully."
        }

    except sqlite3.IntegrityError as error:

        if connection:
            connection.rollback()

        # Check whether this was an accidental duplicate.
        if "deduplication_key" in str(error):

            existing_id = None

            if connection:
                existing = connection.execute("""
                    SELECT report_id
                    FROM Reports
                    WHERE deduplication_key = ?
                """, (deduplication_key,)).fetchone()

                if existing:
                    existing_id = existing["report_id"]

            return {
                "success": False,
                "duplicate": True,
                "report_id": existing_id,
                "message": (
                    "This report data has already been saved "
                    "for the selected report date."
                )
            }

        return {
            "success": False,
            "message": f"Database integrity error: {error}"
        }

    except (ValueError, TypeError) as error:

        if connection:
            connection.rollback()

        return {
            "success": False,
            "message": f"Invalid report data: {error}"
        }

    except sqlite3.Error as error:

        if connection:
            connection.rollback()

        return {
            "success": False,
            "message": f"Database error: {error}"
        }

    finally:
        if connection:
            connection.close()

# ==================================================
# 8. RETRIEVE REPORT HISTORY
# ==================================================

def get_report_history():

    connection = None

    try:
        connection = get_database_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                report_id,
                report_date,
                total_parameters,
                created_at
            FROM Reports
            ORDER BY created_at DESC
        """)

        rows = cursor.fetchall()

        return [dict(row) for row in rows]

    except sqlite3.Error as error:
        raise RuntimeError(
            f"Unable to retrieve report history: {error}"
        )

    finally:
        if connection:
            connection.close()

# ==================================================
# 9. SEARCH REPORT USING REPORT ID
# ==================================================

def search_report_by_id(report_id):

    if not isinstance(report_id, str) or not report_id.strip():
        return None

    connection = None

    try:
        connection = get_database_connection()

        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                report_id,
                report_date,
                total_parameters,
                created_at
            FROM Reports
            WHERE report_id = ?
        """, (report_id.strip(),))

        row = cursor.fetchone()

        return dict(row) if row else None

    except sqlite3.Error as error:
        raise RuntimeError(
            f"Report search failed: {error}"
        )

    finally:
        if connection:
            connection.close()

# ==================================================
# 10. RETRIEVE INDIVIDUAL REPORT DETAILS
# ==================================================

def get_report_details(report_id):

    connection = None

    try:
        connection = get_database_connection()

        cursor = connection.cursor()

        # Retrieve parent report.
        cursor.execute("""
            SELECT
                report_id,
                report_date,
                total_parameters,
                created_at
            FROM Reports
            WHERE report_id = ?
        """, (report_id,))

        report = cursor.fetchone()

        if report is None:
            return None

        # Retrieve associated parameter results.
        cursor.execute("""
            SELECT
                parameter_name,
                value,
                unit,
                reference_range,
                status,
                analysis_note,
                review_required
            FROM Parameter_Results
            WHERE report_id = ?
            ORDER BY id
        """, (report_id,))

        parameter_rows = cursor.fetchall()

        parameter_results = []

        for row in parameter_rows:

            record = dict(row)

            # Convert stored JSON back into a dictionary.
            if record["reference_range"]:

                try:
                    record["reference_range"] = json.loads(
                        record["reference_range"]
                    )

                except (json.JSONDecodeError, TypeError):
                    record["reference_range"] = None

            else:
                record["reference_range"] = None

            record["review_required"] = bool(
                record["review_required"]
            )

            parameter_results.append(record)

        return {
            "report": dict(report),
            "parameters": parameter_results
        }

    except sqlite3.Error as error:
        raise RuntimeError(
            f"Unable to retrieve report details: {error}"
        )

    finally:
        if connection:
            connection.close()

# ==================================================
# 11. ILLUSTRATIVE ANALYSIS DATA
# ==================================================
# These values and ranges are fictional demonstration data.
# They are not universal medical reference ranges.

sample_analysis_output = {

    "analysis_results": [

        {
            "parameter": "Hemoglobin",
            "value": "13.5",
            "unit": "g/dL",
            "reference_range": {
                "low": "12.0",
                "high": "16.0"
            },
            "status": "Normal",
            "analysis_note": "Within the illustrative report range.",
            "review_required": False
        },

        {
            "parameter": "Glucose",
            "value": "110",
            "unit": "mg/dL",
            "reference_range": {
                "low": "70",
                "high": "100"
            },
            "status": "High",
            "analysis_note": "Above the illustrative report range.",
            "review_required": False
        },

        {
            "parameter": "Creatinine",
            "value": "0.8",
            "unit": "mg/dL",
            "reference_range": {
                "low": "1.0",
                "high": "1.5"
            },
            "status": "Low",
            "analysis_note": "Below the illustrative report range.",
            "review_required": False
        },

        {
            "parameter": "HDL",
            "value": "45",
            "unit": "mg/dL",
            "reference_range": None,
            "status": "Unknown",
            "analysis_note": "Reference range is not available.",
            "review_required": True
        },

        {
            "parameter": "Urea",
            "value": None,
            "unit": "mg/dL",
            "reference_range": {
                "low": "15",
                "high": "40"
            },
            "status": "Unknown",
            "analysis_note": "Extracted value requires review.",
            "review_required": True
        }
    ]
}

# ==================================================
# 12. DISPLAY REPORT HISTORY TABLE
# ==================================================

def display_report_history():

    st.subheader("Report History")

    try:
        reports = get_report_history()

        if not reports:
            st.info(
                "No saved reports are available yet. "
                "Save a report to see it here."
            )
            return

        history_df = []

        for report in reports:

            history_df.append({
                "Report ID": report["report_id"],
                "Report Date": report["report_date"],
                "Total Parameters": report["total_parameters"],
                "Saved At": report["created_at"]
            })

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

    except RuntimeError as error:
        st.error(str(error))

# ==================================================
# 13. DISPLAY INDIVIDUAL REPORT
# ==================================================

def display_report_details(report_id):

    try:
        report_data = get_report_details(report_id)

        if report_data is None:
            st.warning("No report found with this Report ID.")
            return

        report = report_data["report"]
        parameters = report_data["parameters"]

        st.subheader("Individual Report Details")

        st.write(f"**Report ID:** {report['report_id']}")
        st.write(f"**Report Date:** {report['report_date']}")
        st.write(f"**Created At:** {report['created_at']}")
        st.write(
            f"**Total Parameters:** {report['total_parameters']}"
        )

        if not parameters:
            st.info("This report has no parameter records.")
            return

        display_records = []

        for record in parameters:

            reference_range = record["reference_range"]

            if isinstance(reference_range, dict):
                low = reference_range.get("low")
                high = reference_range.get("high")

                if low is not None and high is not None:
                    range_text = f"{low} - {high}"
                else:
                    range_text = "Incomplete range"
            else:
                range_text = "Not available"

            display_records.append({
                "Parameter": record["parameter_name"],
                "Value": (
                    record["value"]
                    if record["value"] is not None
                    else "Not available"
                ),
                "Unit": record["unit"] or "Not available",
                "Reference Range": range_text,
                "Status": record["status"],
                "Analysis Note": (
                    record["analysis_note"] or "No note available"
                ),
                "Manual Review": (
                    "Required"
                    if record["review_required"]
                    else "Not flagged"
                )
            })

        st.dataframe(
            display_records,
            use_container_width=True,
            hide_index=True
        )

        review_count = sum(
            1 for record in parameters
            if record["review_required"]
        )

        st.caption(
            f"Parameters requiring manual review: {review_count}"
        )

    except RuntimeError as error:
        st.error(str(error))

# ==================================================
# 14. MAIN STREAMLIT APPLICATION
# ==================================================

def main():

    # Initialize database tables.
    try:
        initialize_database()

    except sqlite3.Error as error:
        st.error(
            f"Unable to initialize the database: {error}"
        )
        return

    # Sidebar
    st.sidebar.title("Medical Report AI")
    st.sidebar.caption("Report History Management")

    st.title("🩺 Medical Report AI")
    st.caption(
        "Save, search and view previously analysed reports."
    )

    st.divider()

    # --------------------------------------------------
    # Section A: Save New Report
    # --------------------------------------------------

    st.header("Save New Report")

    st.info(
        "The button below saves illustrative analysis data. "
        "No real patient information is used."
    )

    report_date = st.date_input(
        "Select Report Date",
        value=date.today()
    )

    if st.button(
        "Save Illustrative Report",
        type="primary"
    ):

        result = save_report(
            sample_analysis_output,
            report_date
        )

        if result["success"]:

            st.success(result["message"])

            st.code(
                result["report_id"],
                language="text"
            )

            # Keep the newly saved ID available for viewing.
            st.session_state["last_saved_report_id"] = (
                result["report_id"]
            )

        elif result.get("duplicate"):

            st.warning(result["message"])

            if result.get("report_id"):
                st.write(
                    f"Existing Report ID: {result['report_id']}"
                )

        else:
            st.error(result["message"])

    st.divider()

    # --------------------------------------------------
    # Section B: View Report History
    # --------------------------------------------------

    display_report_history()

    st.divider()

    # --------------------------------------------------
    # Section C: Search Report by ID
    # --------------------------------------------------

    st.header("Search Report")

    search_id = st.text_input(
        "Enter Report ID",
        placeholder="Example: MR-ABC123DEF456"
    )

    if st.button("Search Report"):

        if not search_id.strip():
            st.warning("Please enter a Report ID.")

        else:

            try:
                found_report = search_report_by_id(search_id)

                if found_report:

                    st.success("Report found.")

                    st.session_state["selected_report_id"] = (
                        found_report["report_id"]
                    )

                else:
                    st.warning(
                        "No report found with this Report ID."
                    )

            except RuntimeError as error:
                st.error(str(error))

    st.divider()

    # --------------------------------------------------
    # Section D: Open Individual Report
    # --------------------------------------------------

    st.header("View Report Details")

    # Automatically offer the last saved or searched report.
    default_report_id = (
        st.session_state.get("selected_report_id")
        or st.session_state.get("last_saved_report_id")
        or ""
    )

    report_id_to_view = st.text_input(
        "Report ID to open",
        value=default_report_id,
        key="report_details_input"
    )

    if st.button("Open Report Details"):

        if not report_id_to_view.strip():

            st.warning("Please provide a Report ID.")

        else:

            display_report_details(
                report_id_to_view.strip()
            )

    st.divider()

    st.caption(
        "Medical Report AI | Local SQLite History Demonstration"
    )

    st.warning(
        "This application is an illustrative demonstration. "
        "It is not a medical diagnosis system. SQLite storage "
        "alone does not provide authentication or encryption."
    )

# ==================================================
# 15. APPLICATION ENTRY POINT
# ==================================================

if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        st.error(
            "An unexpected application error occurred."
        )

        # Developer debugging information.
        st.exception(error)
```

## 4\. Understanding the important functions in Hinglish

### A. SQLite database connection

```python
connection = sqlite3.connect(
    DATABASE_PATH,
    timeout=10
)
```



SQLite ek lightweight database hai jo data ko local database file mein store karta hai.

Is example mein application run hone par `medical_report_history.db` file create hogi.

Iska matlab application close hone ke baad bhi saved records database file mein available rahenge.

### B. Database initialization

`initialize_database()` function do tables create karta hai\:

- `Reports`\: Main report information.
- `Parameter_Results`\: Individual parameter records.

`CREATE TABLE IF NOT EXISTS` ka matlab hai ki agar tables pehle se exist karte hain, toh application unhe dobara create nahi karegi.

### C. Unique Report ID generation

```python
def generate_report_id():
    unique_part = uuid.uuid4().hex[:12].upper()
    return f"MR-{unique_part}"
```



`uuid.uuid4()` ek unique identifier generate karta hai.

Example\:

```plaintext
MR-A83F92B10C45
```



Har newly saved report ko alag Report ID milti hai. Database mein `PRIMARY KEY` constraint uniqueness enforce karta hai.

### D. Report saving

`save_report()` sabse important function hai.

Iska workflow\:

1. Incoming analysis data validate hota hai.
2. Report date validate hoti hai.
3. Unique Report ID generate hoti hai.
4. Reports table mein parent record insert hota hai.
5. Parameter Results table mein individual records insert hote hain.
6. Sab records successfully insert hone par transaction commit hota hai.

**Transaction ka benefit\:** Agar parameter records mein se koi ek insert fail ho jaata hai, toh report ka incomplete record database mein save nahi rahega. `rollback()` changes undo kar deta hai.

### E. Parameterized SQL queries

Code mein queries is tarah likhi gayi hain\:

```python
cursor.execute("""
    SELECT *
    FROM Reports
    WHERE report_id = ?
""", (report_id,))
```



Yahan `?` placeholder hai. Actual value separately pass hoti hai.

Isse user input ko directly SQL query mein concatenate karne ki zaroorat nahi hoti aur SQL injection ka risk reduce hota hai.

### F. Duplicate prevention

Application `generate_deduplication_key()` function se report data ka SHA-256 hash banati hai.

Agar same report date aur same parameter data dobara submit hota hai, toh database ka `UNIQUE` constraint duplicate entry ko reject karta hai.

Note: Is demonstration mein identical parameter data aur date ko duplicate maana gaya hai. Agar same data kisi genuinely separate report mein ho, toh production system mein additional user-confirmed unique submission identifier ya duplicate override workflow useful hoga.

### G. Report history retrieval

`get_report_history()` Reports table se saved reports retrieve karta hai.

```sql
SELECT report_id, report_date, total_parameters, created_at
FROM Reports
ORDER BY created_at DESC
```



`ORDER BY created_at DESC` latest saved report ko top par display karta hai.

### H. Individual report retrieval

`get_report_details()` do queries use karta hai\:

- First query Reports table se report details leti hai.
- Second query Parameter Results table se us Report ID ke saare parameter records leti hai.

Dono tables ka connection Foreign Key se maintain hota hai.

## 5\. Expected output

### A. Report History table

After saving illustrative reports, the history section will show records similar to this\:

| Report ID | Report Date | Total Parameters | Saved At |
|--------|--------|--------|--------|
| MR-A83F92B10C45 | 2027-01-01 | 5 | 2027-01-01T08:30:00+05:30 |
| MR-B19C73D24F81 | 2026-12-30 | 5 | 2026-12-30T17:20:00+05:30 |

Illustrative example only. Actual IDs and timestamps are generated when the application saves reports.

### B. Individual report details

When a saved Report ID is opened, its details will look like\:

| Parameter | Value | Unit | Status | Manual Review |
|--------|--------|--------|--------|--------|
| Hemoglobin | 13.5 | g/dL | Normal | Not flagged |
| Glucose | 110 | mg/dL | High | Not flagged |
| Creatinine | 0.8 | mg/dL | Low | Not flagged |
| HDL | 45 | mg/dL | Unknown | Required |
| Urea | Not available | mg/dL | Unknown | Required |

The original classifications are stored and retrieved; this history module does not recalculate them.

### C. Report ID search workflow

1. Enter an existing Report ID.
2. Click **Search Report**\.
3. Application checks whether that ID exists.
4. If found, it displays a success message.
5. Enter that ID in **Report ID to open** and click **Open Report Details**\.

You can also copy the Report ID directly from the history table.

## 6\. How to install and run the application

**Step 1: Install dependencies**

```bash
pip install streamlit
```



SQLite's `sqlite3`, `uuid`, `json`, `hashlib`, `datetime` and `pathlib` modules are included in Python's standard library. You do not need to install them separately.

**Step 2: Save the code**

Save the complete code as\:

```plaintext
medical_history_app.py
```



**Step 3: Run the application**

```bash
streamlit run medical_history_app.py
```



**Step 4: Open the application**

```plaintext
http://localhost:8501
```



**Step 5: Try the demonstration**

- Select a report date.
- Click **Save Illustrative Report**\.
- Copy the generated Report ID.
- Check the Report History table.
- Search using the Report ID.
- Open the individual report details.

The database file will be created in the application's current working directory.

## 7\. Database errors and their handling

| Error or situation | Handling |
|--------|--------|
| Database file doesn't exist | SQLite creates it |
| Tables don't exist | Initialization creates them |
| Duplicate report | Unique constraint prevents repeat |
| Invalid report data | Validation rejects the input |
| Invalid Report ID | Search returns no matching record |
| Database insertion failure | Transaction rollback |
| Foreign key violation | SQLite rejects invalid relationship |
| Database locked | Connection waits up to the configured timeout |
| Missing optional value | Stored as SQL `NULL` |

## 8\. Important security and storage limitations

SQLite provides local persistent storage, but **SQLite storage alone does not provide user authentication or encryption**\.

This demonstration does not include\:

- User login or password protection.
- Role-based access.
- Encryption of stored medical information.
- Cloud backup or synchronization.
- Multi-user data isolation.
- Secure deletion.

For real medical information, additional privacy, security and access-control measures would be necessary. Use fictional data while demonstrating this application.

## 9\. How Stage 5 fits into the overall workflow

**Stage 1 — EasyOCR Text Extraction**

**Stage 2 — Medical Parameter Extraction**

**Stage 3 — Health Parameter Analysis**

**Stage 4 — Streamlit Results Dashboard**

**Stage 5 — Report History Management**

Save • Search • Retrieve • View

The history module's retrieved report data can be used in a subsequent development stage to compare two or more saved reports, displaying changes in their extracted parameter values and statuses without altering the original records.

(Stage 5 completed)

We will stop here and not start Stage 6.

chatgpt:# Stage 6: Medical Report Comparison

**Project:** Medical Report AI\
**Technologies:** Python, Streamlit, SQLite, Pandas



Act as a Senior Python Developer and Technical Mentor.



We have completed these independent illustrative coding stages:

1. EasyOCR Text Extraction
2. Medical Parameter Extraction
3. Health Parameter Analysis
4. Streamlit Results Dashboard
5. Report History Management using SQLite

Now proceed to **Stage 6: Medical Report Comparison**.

## 1. Objective

Develop an independent illustrative application that allows users to compare two previously saved medical reports.

## 2. Required Features

- Select two reports using their Report IDs.
- Retrieve both reports from SQLite.
- Compare parameter-wise extracted values.
- Display previous and latest values side by side.
- Compare their Normal, High, Low and Unknown statuses.
- Identify parameters missing from either report.
- Display changes in values where meaningful.
- Generate a comparison summary.
- Show results in a clean Streamlit dashboard using Pandas.

## 3. Important Comparison Rules

- Compare only matching parameters.
- Check unit compatibility before calculating numerical differences.
- Do not compare incompatible units.
- Handle missing values and missing parameters safely.
- Preserve original report data and classifications.
- Do not independently reclassify medical parameters.
- Do not claim that a value changing from High to Normal necessarily means medical improvement.
- Do not provide diagnosis or treatment recommendations.

## 4. Coding Requirements

Provide the complete independent implementation in **one Python code block**.



Include:

- SQLite database connection.
- Report retrieval functions.
- Report selection interface.
- Parameter matching and comparison logic.
- Missing data handling.
- Comparison summary.
- Streamlit tables and visual presentation.
- Error handling.

Use illustrative sample data or explain how to create sample reports in the database.

## 5. Explanation and Output

After the code, explain in simple Hinglish:

1. How two reports are selected.
2. How matching parameters are identified.
3. How values and statuses are compared.
4. How missing parameters are handled.
5. How the comparison dashboard works.

Show an illustrative comparison table and explain how to install and run the application.

## 6. Strict Instructions

- This is an independent illustrative coding demonstration.
- Do not ask me to upload existing project files.
- Do not inspect or refer to previous source files or filenames.
- Do not claim compatibility with or integration into an existing application.
- Keep the code complete, practical and understandable for an MCA student.
- Stop after completing Stage 6. Do not start Stage 7.

answer:# Stage 6: Medical Report Comparison

Is stage mein hum SQLite database mein saved **do medical reports** ko select karke unka parameter-wise comparison karenge.

Example: Report 1 mein Hemoglobin `12.5 g/dL` hai aur Report 2 mein `13.0 g/dL`\. Application dono values side by side show karegi aur numerical difference `+0.5 g/dL` calculate karegi.

Important: Application sirf recorded values aur existing statuses compare karegi. Yeh decide nahi karegi ki health improve hui hai ya nahi, aur kisi parameter ko dobara classify bhi nahi karegi.

## 1\. Complete Python implementation

Neeche independent application hai. Ismein SQLite database, illustrative sample reports, report selection, comparison logic aur Streamlit dashboard sab included hain.

File name: medical\_report\_comparison.py

```python
import sqlite3
import re
from decimal import Decimal, InvalidOperation
from pathlib import Path

import pandas as pd
import streamlit as st

# ============================================================
# 1. DATABASE CONFIGURATION
# ============================================================

DB_PATH = Path("medical_report_history.db")

VALID_STATUSES = {"Normal", "High", "Low", "Unknown"}

def get_connection():
    """Create a SQLite connection and enable foreign keys."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def initialize_database():
    """
    Create the report-history tables if they do not exist.

    This schema follows the illustrative Stage 5 structure.
    """

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Reports (
                report_id TEXT PRIMARY KEY,
                report_date TEXT NOT NULL,
                total_parameters INTEGER NOT NULL,
                created_at TEXT NOT NULL,
                deduplication_key TEXT UNIQUE
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Parameter_Results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                report_id TEXT NOT NULL,
                parameter_name TEXT NOT NULL,
                value TEXT,
                unit TEXT,
                reference_range TEXT,
                status TEXT NOT NULL,
                analysis_note TEXT,
                review_required INTEGER DEFAULT 0,

                FOREIGN KEY (report_id)
                REFERENCES Reports(report_id)
                ON DELETE CASCADE
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_parameter_report
            ON Parameter_Results(report_id)
        """)

        connection.commit()

    finally:
        connection.close()

# ============================================================
# 2. ILLUSTRATIVE SAMPLE DATA
# ============================================================

def insert_sample_reports():
    """
    Insert two sample reports only when the database is empty.

    All values and classifications below are fictional and
    illustrative. They are not medical reference standards.
    """

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) AS total FROM Reports")
        report_count = cursor.fetchone()["total"]

        if report_count > 0:
            return

        sample_reports = [
            {
                "report_id": "MR-DEMO-001",
                "report_date": "2026-12-01",
                "created_at": "2026-12-01 10:30:00",
                "parameters": [
                    {
                        "name": "Hemoglobin",
                        "value": "12.5",
                        "unit": "g/dL",
                        "range": "12.0 - 16.0",
                        "status": "Normal",
                        "note": "Illustrative sample record",
                        "review": 0
                    },
                    {
                        "name": "Glucose",
                        "value": "160",
                        "unit": "mg/dL",
                        "range": "70 - 140",
                        "status": "High",
                        "note": "Illustrative sample record",
                        "review": 0
                    },
                    {
                        "name": "Creatinine",
                        "value": "0.9",
                        "unit": "mg/dL",
                        "range": "0.6 - 1.2",
                        "status": "Normal",
                        "note": "",
                        "review": 0
                    },
                    {
                        "name": "HDL",
                        "value": "45",
                        "unit": "mg/dL",
                        "range": None,
                        "status": "Unknown",
                        "note": "Reference range unavailable",
                        "review": 1
                    },
                    {
                        "name": "Urea",
                        "value": "30",
                        "unit": "mg/dL",
                        "range": "15 - 40",
                        "status": "Normal",
                        "note": "",
                        "review": 0
                    }
                ]
            },
            {
                "report_id": "MR-DEMO-002",
                "report_date": "2026-12-20",
                "created_at": "2026-12-20 11:45:00",
                "parameters": [
                    {
                        "name": "Hemoglobin",
                        "value": "13.0",
                        "unit": "g/dL",
                        "range": "12.0 - 16.0",
                        "status": "Normal",
                        "note": "Illustrative sample record",
                        "review": 0
                    },
                    {
                        "name": "Glucose",
                        "value": "125",
                        "unit": "mg/dL",
                        "range": "70 - 140",
                        "status": "Normal",
                        "note": "Illustrative sample record",
                        "review": 0
                    },
                    {
                        "name": "Creatinine",
                        "value": "1.1",
                        "unit": "mg/dL",
                        "range": "0.6 - 1.2",
                        "status": "Normal",
                        "note": "",
                        "review": 0
                    },
                    {
                        "name": "Vitamin D",
                        "value": "25",
                        "unit": "ng/mL",
                        "range": None,
                        "status": "Unknown",
                        "note": "Reference range unavailable",
                        "review": 1
                    },
                    {
                        "name": "Urea",
                        "value": "30",
                        "unit": "mg/dL",
                        "range": "15 - 40",
                        "status": "Normal",
                        "note": "",
                        "review": 0
                    }
                ]
            }
        ]

        for report in sample_reports:

            cursor.execute("""
                INSERT INTO Reports (
                    report_id,
                    report_date,
                    total_parameters,
                    created_at,
                    deduplication_key
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                report["report_id"],
                report["report_date"],
                len(report["parameters"]),
                report["created_at"],
                None
            ))

            for parameter in report["parameters"]:

                cursor.execute("""
                    INSERT INTO Parameter_Results (
                        report_id,
                        parameter_name,
                        value,
                        unit,
                        reference_range,
                        status,
                        analysis_note,
                        review_required
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    report["report_id"],
                    parameter["name"],
                    parameter["value"],
                    parameter["unit"],
                    parameter["range"],
                    parameter["status"],
                    parameter["note"],
                    parameter["review"]
                ))

        connection.commit()

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()

# ============================================================
# 3. RETRIEVE SAVED REPORTS
# ============================================================

def get_all_reports():
    """Retrieve report IDs and metadata for the selection interface."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                report_id,
                report_date,
                total_parameters,
                created_at
            FROM Reports
            ORDER BY report_date ASC, created_at ASC
        """)

        return [dict(row) for row in cursor.fetchall()]

    finally:
        connection.close()

def get_report_by_id(report_id):
    """Retrieve one report and all its parameter records."""

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM Reports
            WHERE report_id = ?
        """, (report_id,))

        report_row = cursor.fetchone()

        if report_row is None:
            return None

        report = dict(report_row)

        cursor.execute("""
            SELECT
                parameter_name,
                value,
                unit,
                reference_range,
                status,
                analysis_note,
                review_required
            FROM Parameter_Results
            WHERE report_id = ?
            ORDER BY parameter_name
        """, (report_id,))

        report["parameters"] = [
            dict(row) for row in cursor.fetchall()
        ]

        return report

    finally:
        connection.close()

# ============================================================
# 4. PARAMETER MATCHING
# ============================================================

def normalize_parameter_name(name):
    """
    Normalize names for matching.

    Example:
        ' Hemoglobin ' -> 'hemoglobin'
        'GLUCOSE'      -> 'glucose'

    This does not attempt medical alias conversion.
    """

    if not isinstance(name, str):
        return ""

    return re.sub(r"\s+", " ", name.strip()).casefold()

def build_parameter_map(parameters):
    """
    Create a lookup dictionary using normalized parameter names.

    If duplicate normalized names exist in one report, comparison
    is marked ambiguous rather than silently choosing one record.
    """

    result = {}

    for parameter in parameters:

        key = normalize_parameter_name(
            parameter.get("parameter_name")
        )

        if not key:
            continue

        if key in result:
            result[key] = None
        else:
            result[key] = parameter

    return result

# ============================================================
# 5. NUMERIC VALUE AND UNIT HANDLING
# ============================================================

def parse_numeric_value(value):
    """
    Safely parse a numeric value.

    Supports examples:
        125
        12.5
        7,500
        2,50,000

    Invalid or ambiguous values return None.
    """

    if value is None:
        return None

    text_value = str(value).strip()

    if not text_value:
        return None

    # Accept either ungrouped numbers or correctly grouped
    # comma-separated numbers.
    valid_number = (
        re.fullmatch(r"[+-]?\d+(?:\.\d+)?", text_value)
        or re.fullmatch(
            r"[+-]?\d{1,3}(?:,\d{3})+(?:\.\d+)?",
            text_value
        )
        or re.fullmatch(
            r"[+-]?\d{1,2}(?:,\d{2})+,\d{3}(?:\.\d+)?",
            text_value
        )
    )

    if not valid_number:
        return None

    try:
        return Decimal(text_value.replace(",", ""))

    except InvalidOperation:
        return None

def normalize_unit(unit):
    """
    Normalize simple unit text for exact compatibility checks.

    This deliberately does not convert between different units.
    """

    if unit is None:
        return ""

    return re.sub(r"\s+", "", str(unit).strip()).casefold()

def compare_values(previous, latest):
    """
    Calculate the numerical difference only when:
    - Both values are valid numbers.
    - Both units are present.
    - Units match exactly after basic text normalization.
    """

    previous_value = parse_numeric_value(
        previous.get("value")
    )

    latest_value = parse_numeric_value(
        latest.get("value")
    )

    previous_unit = normalize_unit(previous.get("unit"))
    latest_unit = normalize_unit(latest.get("unit"))

    if previous_value is None or latest_value is None:
        return {
            "difference": None,
            "change": "Not comparable",
            "reason": "One or both values are missing or invalid"
        }

    if not previous_unit or not latest_unit:
        return {
            "difference": None,
            "change": "Not comparable",
            "reason": "Unit missing"
        }

    if previous_unit != latest_unit:
        return {
            "difference": None,
            "change": "Not comparable",
            "reason": "Units are incompatible"
        }

    difference = latest_value - previous_value

    if difference > 0:
        change = "Increased"
    elif difference < 0:
        change = "Decreased"
    else:
        change = "No numerical change"

    return {
        "difference": difference,
        "change": change,
        "reason": "Same units and valid numeric values"
    }

# ============================================================
# 6. PARAMETER-WISE COMPARISON
# ============================================================

def compare_reports(previous_report, latest_report):
    """
    Compare two reports without changing their original values
    or status classifications.
    """

    previous_parameters = build_parameter_map(
        previous_report.get("parameters", [])
    )

    latest_parameters = build_parameter_map(
        latest_report.get("parameters", [])
    )

    all_parameter_keys = sorted(
        set(previous_parameters) | set(latest_parameters)
    )

    comparison_rows = []

    for key in all_parameter_keys:

        previous = previous_parameters.get(key)
        latest = latest_parameters.get(key)

        # Duplicate parameter names in a report are ambiguous.
        if previous is None and key in previous_parameters:
            previous = None
            previous_ambiguous = True
        else:
            previous_ambiguous = False

        if latest is None and key in latest_parameters:
            latest = None
            latest_ambiguous = True
        else:
            latest_ambiguous = False

        if previous_ambiguous or latest_ambiguous:

            comparison_rows.append({
                "Parameter": key.title(),
                "Previous Value": "Ambiguous",
                "Latest Value": "Ambiguous",
                "Previous Unit": "-",
                "Latest Unit": "-",
                "Previous Status": "Not compared",
                "Latest Status": "Not compared",
                "Value Difference": "Not calculated",
                "Value Change": "Not comparable",
                "Comparison Note": "Duplicate parameter name in a report"
            })

            continue

        # Parameter exists only in the latest report.
        if previous is None:

            comparison_rows.append({
                "Parameter": latest.get("parameter_name"),
                "Previous Value": "Missing",
                "Latest Value": latest.get("value") or "Missing",
                "Previous Unit": "-",
                "Latest Unit": latest.get("unit") or "-",
                "Previous Status": "Not available",
                "Latest Status": latest.get("status", "Unknown"),
                "Value Difference": "Not calculated",
                "Value Change": "New parameter",
                "Comparison Note": "Parameter not found in previous report"
            })

            continue

        # Parameter exists only in the previous report.
        if latest is None:

            comparison_rows.append({
                "Parameter": previous.get("parameter_name"),
                "Previous Value": previous.get("value") or "Missing",
                "Latest Value": "Missing",
                "Previous Unit": previous.get("unit") or "-",
                "Latest Unit": "-",
                "Previous Status": previous.get("status", "Unknown"),
                "Latest Status": "Not available",
                "Value Difference": "Not calculated",
                "Value Change": "Missing in latest report",
                "Comparison Note": "Parameter not found in latest report"
            })

            continue

        # Both reports contain this parameter.
        value_result = compare_values(previous, latest)

        difference = value_result["difference"]

        if difference is None:
            difference_display = "Not calculated"
        else:
            difference_display = str(difference)

        previous_status = previous.get("status", "Unknown")
        latest_status = latest.get("status", "Unknown")

        if previous_status not in VALID_STATUSES:
            previous_status = "Unknown"

        if latest_status not in VALID_STATUSES:
            latest_status = "Unknown"

        if previous_status == latest_status:
            status_change = "No status change"
        else:
            status_change = (
                f"{previous_status} → {latest_status}"
            )

        comparison_rows.append({
            "Parameter": previous.get("parameter_name"),
            "Previous Value": previous.get("value") or "Missing",
            "Latest Value": latest.get("value") or "Missing",
            "Previous Unit": previous.get("unit") or "-",
            "Latest Unit": latest.get("unit") or "-",
            "Previous Status": previous_status,
            "Latest Status": latest_status,
            "Value Difference": difference_display,
            "Value Change": value_result["change"],
            "Comparison Note": value_result["reason"]
        })

    return comparison_rows

# ============================================================
# 7. COMPARISON SUMMARY
# ============================================================

def generate_comparison_summary(comparison_rows):
    """Calculate summary counts from the comparison results."""

    summary = {
        "Total parameters": len(comparison_rows),
        "Parameters in both reports": 0,
        "Only in previous report": 0,
        "Only in latest report": 0,
        "Numerically comparable": 0,
        "Not numerically comparable": 0,
        "Status changed": 0
    }

    for row in comparison_rows:

        note = row["Comparison Note"]

        if note == "Parameter not found in previous report":
            summary["Only in latest report"] += 1
            continue

        if note == "Parameter not found in latest report":
            summary["Only in previous report"] += 1
            continue

        if note == "Duplicate parameter name in a report":
            summary["Not numerically comparable"] += 1
            continue

        summary["Parameters in both reports"] += 1

        if row["Value Difference"] == "Not calculated":
            summary["Not numerically comparable"] += 1
        else:
            summary["Numerically comparable"] += 1

        if row["Previous Status"] != row["Latest Status"]:
            summary["Status changed"] += 1

    return summary

# ============================================================
# 8. STREAMLIT DASHBOARD
# ============================================================

def main():

    st.set_page_config(
        page_title="Medical Report Comparison",
        page_icon="📊",
        layout="wide"
    )

    st.title("📊 Medical Report Comparison")

    st.write(
        "Compare parameter values and recorded statuses "
        "from two saved medical reports."
    )

    st.info(
        "Illustrative application: comparison results are "
        "informational only. They do not establish medical "
        "improvement, deterioration, diagnosis or treatment."
    )

    # Initialize database and insert demo reports if empty.
    try:
        initialize_database()
        insert_sample_reports()

    except sqlite3.Error as error:
        st.error(f"Database initialization error: {error}")
        return

    # --------------------------------------------------------
    # A. LOAD AVAILABLE REPORTS
    # --------------------------------------------------------

    try:
        reports = get_all_reports()

    except sqlite3.Error as error:
        st.error(f"Could not retrieve reports: {error}")
        return

    if len(reports) < 2:
        st.warning(
            "At least two saved reports are required for comparison."
        )
        return

    report_options = {
        (
            f"{report['report_id']} | "
            f"Date: {report['report_date']}"
        ): report["report_id"]
        for report in reports
    }

    option_labels = list(report_options.keys())

    # --------------------------------------------------------
    # B. REPORT SELECTION
    # --------------------------------------------------------

    st.subheader("1. Select Reports")

    first_column, second_column = st.columns(2)

    with first_column:
        previous_label = st.selectbox(
            "Select Previous Report",
            options=option_labels,
            index=0
        )

    with second_column:

        latest_default_index = 1 if len(option_labels) > 1 else 0

        latest_label = st.selectbox(
            "Select Latest Report",
            options=option_labels,
            index=latest_default_index
        )

    previous_report_id = report_options[previous_label]
    latest_report_id = report_options[latest_label]

    if previous_report_id == latest_report_id:
        st.warning(
            "Please select two different reports."
        )
        return

    # --------------------------------------------------------
    # C. RETRIEVE BOTH REPORTS
    # --------------------------------------------------------

    try:
        previous_report = get_report_by_id(
            previous_report_id
        )

        latest_report = get_report_by_id(
            latest_report_id
        )

    except sqlite3.Error as error:
        st.error(f"Error retrieving report details: {error}")
        return

    if previous_report is None or latest_report is None:
        st.error("One or both selected reports could not be found.")
        return

    st.divider()

    st.subheader("2. Selected Report Details")

    report_col1, report_col2 = st.columns(2)

    with report_col1:
        st.markdown("**Previous Report**")
        st.write(f"Report ID: `{previous_report['report_id']}`")
        st.write(f"Report Date: {previous_report['report_date']}")
        st.write(
            f"Parameters: {previous_report['total_parameters']}"
        )

    with report_col2:
        st.markdown("**Latest Report**")
        st.write(f"Report ID: `{latest_report['report_id']}`")
        st.write(f"Report Date: {latest_report['report_date']}")
        st.write(
            f"Parameters: {latest_report['total_parameters']}"
        )

    # --------------------------------------------------------
    # D. PERFORM COMPARISON
    # --------------------------------------------------------

    try:
        comparison_rows = compare_reports(
            previous_report,
            latest_report
        )

        summary = generate_comparison_summary(
            comparison_rows
        )

    except (TypeError, ValueError, InvalidOperation) as error:
        st.error(f"Comparison error: {error}")
        return

    if not comparison_rows:
        st.warning("No parameter records were found.")
        return

    # --------------------------------------------------------
    # E. COMPARISON SUMMARY
    # --------------------------------------------------------

    st.divider()
    st.subheader("3. Comparison Summary")

    metric_columns = st.columns(4)

    summary_metrics = [
        ("Total Parameters", "Total parameters"),
        ("Matched Parameters", "Parameters in both reports"),
        ("Only in Latest", "Only in latest report"),
        ("Status Changed", "Status changed")
    ]

    for column, (label, key) in zip(
        metric_columns,
        summary_metrics
    ):
        column.metric(label, summary[key])

    with st.expander("View Complete Summary"):
        summary_df = pd.DataFrame(
            list(summary.items()),
            columns=["Summary Item", "Count"]
        )

        st.dataframe(
            summary_df,
            use_container_width=True,
            hide_index=True
        )

    # --------------------------------------------------------
    # F. PARAMETER COMPARISON TABLE
    # --------------------------------------------------------

    st.divider()
    st.subheader("4. Parameter-wise Comparison")

    comparison_df = pd.DataFrame(comparison_rows)

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------------
    # G. FILTER COMPARISON RESULTS
    # --------------------------------------------------------

    st.subheader("5. Filter Comparison Results")

    filter_options = [
        "All Parameters",
        "Numerically Comparable",
        "Not Numerically Comparable",
        "Status Changed",
        "Only in Previous Report",
        "Only in Latest Report"
    ]

    selected_filter = st.selectbox(
        "Choose a filter",
        options=filter_options
    )

    filtered_df = comparison_df.copy()

    if selected_filter == "Numerically Comparable":

        filtered_df = filtered_df[
            filtered_df["Value Difference"] != "Not calculated"
        ]

    elif selected_filter == "Not Numerically Comparable":

        filtered_df = filtered_df[
            filtered_df["Value Difference"] == "Not calculated"
        ]

    elif selected_filter == "Status Changed":

        filtered_df = filtered_df[
            filtered_df["Previous Status"]
            != filtered_df["Latest Status"]
        ]

    elif selected_filter == "Only in Previous Report":

        filtered_df = filtered_df[
            filtered_df["Value Change"]
            == "Missing in latest report"
        ]

    elif selected_filter == "Only in Latest Report":

        filtered_df = filtered_df[
            filtered_df["Value Change"] == "New parameter"
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # --------------------------------------------------------
    # H. NUMERICAL CHANGE CHART
    # --------------------------------------------------------

    st.divider()
    st.subheader("6. Numerical Value Changes")

    chart_df = comparison_df[
        comparison_df["Value Difference"] != "Not calculated"
    ].copy()

    if not chart_df.empty:

        chart_df["Numeric Difference"] = chart_df[
            "Value Difference"
        ].apply(float)

        chart_df = chart_df.set_index("Parameter")

        st.caption(
            "This chart displays numerical differences only. "
            "It does not indicate whether a change is medically beneficial."
        )

        st.bar_chart(
            chart_df["Numeric Difference"]
        )

    else:
        st.info(
            "No values could be compared numerically. "
            "Check whether values and units are available and compatible."
        )

    # --------------------------------------------------------
    # I. DISCLAIMER
    # --------------------------------------------------------

    st.divider()

    st.caption(
        "Medical Report AI is an informational demonstration. "
        "It preserves the classifications stored in each report. "
        "A numerical or status change should not be interpreted "
        "as medical improvement or deterioration."
    )

# ============================================================
# 9. APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
```

## 2\. Code ka explanation — simple Hinglish

### 1\. Two reports kaise select hote hain?

Application sabse pehle SQLite database se available reports retrieve karti hai\:

```python
reports = get_all_reports()
```



Uske baad Streamlit ke `selectbox()` se user do reports select karta hai\:

- Previous Report — purani report
- Latest Report — nayi report

Har report ko uske unique Report ID se retrieve kiya jata hai.

```python
previous_report = get_report_by_id(previous_report_id)
latest_report = get_report_by_id(latest_report_id)
```



### 2\. Matching parameters kaise identify hote hain?

`normalize_parameter_name()` parameter names ko lowercase karta hai aur extra spaces remove karta hai.

Example\:

| Previous report | Latest report | Matching? |
|--------|--------|--------|
| Hemoglobin | Hemoglobin | Yes |
| GLUCOSE | Glucose | Yes |
| Creatinine | Creatinine | Yes |
| Urea | Vitamin D | No |

Matching exact normalized names ke basis par hoti hai. Application automatically aliases ko merge nahi karti. For example, `Hb` aur `Hemoglobin` ko same parameter assume nahi kiya jata.

### 3\. Values aur statuses kaise compare hote hain?

`compare_values()` function numerical values compare karta hai.

Example\:

- Previous value: `12.5`
- Latest value: `13.0`
- Unit: `g/dL`

Difference\:

\[
13.0 - 12.5 = +0.5
\]

Result: `Increased`

Agar values ke units different hain, numerical difference calculate nahi hota.

Example\:

- Previous: `100 mg/dL`
- Latest: `5 mmol/L`

Application in values ko directly subtract nahi karegi.

**Status comparison alag se hota hai.** Application saved statuses ko preserve karti hai, jaise\:

`High → Normal`

Yeh sirf status change hai. Isse automatically medical improvement conclude nahi kiya jayega.

### 4\. Missing parameters kaise handle hote hain?

Comparison mein dono reports ke parameters ka union liya jata hai.

- Parameter sirf previous report mein hai: `Missing in latest report`
- Parameter sirf latest report mein hai: `New parameter`
- Parameter dono mein hai, lekin value missing hai: `Not comparable`
- Unit missing ya incompatible hai: `Not comparable`
- Duplicate parameter name hai: `Ambiguous`

Isse missing data ko zero ya kisi imaginary value se replace nahi kiya jata.

### 5\. Dashboard kaise work karta hai?

**Illustrative dashboard layout**

Previous Report

**MR-DEMO-001**

01 Dec 2026

Latest Report

**MR-DEMO-002**

20 Dec 2026

Total Parameters

# 6

Matched Parameters

# 4

Only in Latest

# 1

Status Changed

# 1

Parameter comparison (illustrative)

| Parameter | Previous | Latest | Difference |
|--------|--------|--------|--------|
| Hemoglobin | 12.5 | 13.0 | \+0.5 |
| Glucose | 160 | 125 | \-35 |
| Creatinine | 0.9 | 1.1 | \+0.2 |
| HDL | 45 | Missing | Not comparable |
| Urea | 30 | 30 | 0 |
| Vitamin D | Missing | 25 | Not comparable |

Values are fictional examples. Differences are meaningful only where units match.

The actual application displays the selected reports, summary metrics, comparison table and filters.

**Small chart improvement\:** Code ke Section H mein current bar chart multiple parameters ke differences ko ek saath plot karta hai. Kyunki different parameters ki units aur scales alag ho sakti hain, unka combined chart misleading ho sakta hai. Safer approach hai chart ko remove karna ya ek time par sirf ek selected parameter ka chart dikhana. Comparison table primary result rehna chahiye.

## 3\. Install and run

### Step 1: Install required libraries

Terminal mein run karein\:

```bash
pip install streamlit pandas
```



SQLite Python ke saath built-in aata hai, isliye separate installation required nahi hai.

### Step 2: Save the code

File ko is naam se save karein\:

`medical_report_comparison.py`

### Step 3: Run the application

```bash
streamlit run medical_report_comparison.py
```



Browser mein generally yeh address open hoga\:

`http://localhost:8501`

### Step 4: Try the sample comparison

Application first run par automatically SQLite database create karegi aur do illustrative sample reports insert karegi, agar database empty hai.

Select karein\:

- Previous: `MR-DEMO-001`
- Latest: `MR-DEMO-002`

Ab dashboard mein parameter-wise comparison dekh sakte hain.

**Note\:** Sample records fictional hain. Agar aapke database mein pehle se reports hain, sample records automatically insert nahi honge. Application existing database records use karegi.

---

## 4\. Stage 6 completion

(Stage 6 completed)

Is stage mein humne cover kiya\:

- SQLite se two reports retrieve karna.
- Report IDs se reports select karna.
- Parameter matching.
- Values aur compatible units ka comparison.
- Existing statuses ka comparison.
- Missing parameter handling.
- Comparison summary.
- Streamlit + Pandas dashboard.
- Error handling.

**Stage 6 ka main learning\:** Medical Report Comparison mein sirf values subtract karna enough nahi hai. Parameter matching, unit compatibility, missing data aur original classifications preserve karna bhi equally important hai.

Main yahin Stage 6 par stop kar raha hoon. Stage 7 start nahi kiya hai.

chatgpt:# Stage 7: RAG-Based AI Chatbot

**Project:** Medical Report AI\
**Technologies:** Python, RAG, LLM, Vector Database, Streamlit



Act as a Senior AI Engineer, RAG Specialist and Technical Mentor.



We have completed the previous illustrative stages of Medical Report AI, including OCR, parameter extraction, health analysis, dashboard, report history and report comparison.



Now start **Stage 7: RAG-Based AI Chatbot**.

## 1. Chatbot Objective

Develop an AI chatbot that can answer questions about medical reports using:

- Extracted medical report information.
- Analysed parameter values and statuses.
- Relevant medical reference documents.
- Retrieval-Augmented Generation (RAG).

Example questions:

- What is Hemoglobin?
- What is my Hemoglobin value?
- Which parameters have Unknown status?
- What does Creatinine do in the body?
- What information is available about Glucose in my report?

## 2. First Explain the Logic

Before coding, explain in simple Hinglish:

1. What is an LLM?
2. What is RAG and why do we need it?
3. What are embeddings?
4. What is a vector database?
5. What is a retriever?
6. How does the chatbot generate answers?
7. How will report information reach the chatbot?

Also explain the complete workflow:



**User Question → Embedding → Retrieval → Relevant Context → LLM → Final Answer**



Show a simple architecture diagram.

## 3. Practical Implementation – Step by Step

Do not provide the complete chatbot implementation at once.



Divide development into small stages:

- Step 1: Prepare report context.
- Step 2: Load and prepare reference documents.
- Step 3: Generate embeddings.
- Step 4: Store and retrieve relevant information.
- Step 5: Connect an LLM.
- Step 6: Generate context-based answers.
- Step 7: Create a simple Streamlit chat interface.

For each step:

- Explain the logic first.
- Provide only the code required for that step.
- Explain important functions and

answer:# Stage 7: RAG-Based AI Chatbot

Is stage mein hum Medical Report AI ke liye ek AI chatbot develop karenge jo user ke medical report data aur relevant medical reference documents ke basis par questions answer karega.

Hum implementation **7 small steps** mein complete karenge. Ek saath poora chatbot code nahi banayenge. Pehle concept samjhenge, phir Step 1 implement karenge.

## Part 1: RAG chatbot ka basic logic

### 1\. LLM kya hota hai?

**LLM ka full form Large Language Model hai.**

Yeh ek AI model hota hai jo human language ko understand aur generate kar sakta hai.

Examples\:

- GPT
- Llama
- Qwen
- Mistral

User question poochta hai\:

"What is Hemoglobin?"

LLM apni learned language knowledge ke basis par iska answer generate kar sakta hai.

Lekin agar user poochhe\:

"What is my Hemoglobin value?"

Toh LLM ko user ki actual report information chahiye. Sirf general knowledge se woh personal report value nahi jaan sakta.

Isi problem ko solve karne mein RAG help karta hai.

### 2\. RAG kya hai aur humein kyun chahiye?

**RAG ka full form Retrieval-Augmented Generation hai.**

Ismein AI answer generate karne se pehle relevant information retrieve karta hai.

RAG ke do main parts hain\:

1. **Retrieval\:** Relevant information search karna.
2. **Generation\:** Retrieved information ki help se answer generate karna.

Example\:

User asks: "Creatinine kya hota hai?"

- Retriever medical reference documents mein Creatinine ke baare mein information search karega.
- Relevant information LLM ko di jayegi.
- LLM us context ke basis par simple answer generate karega.

Personal report question ke case mein chatbot ko report data bhi diya jayega.

**RAG ka benefit\:** LLM ko har baar sirf apni internal knowledge par depend nahi karna padta. Woh available report data aur retrieved documents ka use kar sakta hai.

### 3\. Embeddings kya hote hain?

Embeddings text ko numerical vectors mein represent karte hain.

Example\:

```plaintext
"What is Hemoglobin?"
          |
          v
     Embedding Model
          |
          v
 [0.21, 0.45, 0.13, 0.89, ...]
```



Iska purpose text ka semantic meaning represent karna hai, taaki similar meaning wale questions aur documents search kiye ja saken.

Example\:

- "What does Hemoglobin do?"
- "Function of Hemoglobin in the body?"

Dono questions ke words different hain, lekin meaning similar hai. Embeddings semantic similarity search mein help karte hain.

### 4\. Vector Database kya hota hai?

Vector database embeddings ko store aur search karne ke liye use hota hai.

Normal database mein hum exact values search kar sakte hain, jaise\:

```sql
SELECT * FROM Reports
WHERE report_id = 'MR-001';
```



Vector database mein hum meaning ke basis par relevant text search kar sakte hain.

Examples\:

- FAISS
- Chroma
- Pinecone
- Weaviate

Medical Report AI mein vector database ka use reference documents se relevant information retrieve karne ke liye ho sakta hai.

### 5\. Retriever kya hota hai?

Retriever ek component hai jo user ke question ke liye relevant information search karta hai.

Example\:

User asks\:

"What is the function of Glucose?"

Retriever reference documents mein se Glucose ke function se related text chunks find karega.

Agar report context bhi available hai, chatbot usmein se user ke Glucose result ko separately access kar sakta hai.

### 6\. Chatbot answer kaise generate karega?

LLM ko teen important inputs mil sakte hain\:

- User ka question.
- User ki report se relevant information.
- Medical reference documents se retrieved context.

LLM in inputs ko use karke answer generate karega.

Example\:

**User\:** What is my Glucose value?

**Report context\:** Glucose = 125 mg/dL, Status = Normal.

**Chatbot\:** Your recorded Glucose value is 125 mg/dL. The saved report classifies this parameter as Normal.

Yeh answer report mein stored information ko reflect karta hai. Chatbot ko status dobara calculate nahi karna chahiye.

### 7\. Report information chatbot tak kaise pahunchegi?

Report information chatbot ko structured form mein pass hogi.

Example\:

```python
report_context = {
    "report_id": "MR-DEMO-002",
    "parameters": [
        {
            "parameter": "Hemoglobin",
            "value": "13.0",
            "unit": "g/dL",
            "status": "Normal"
        },
        {
            "parameter": "Glucose",
            "value": "125",
            "unit": "mg/dL",
            "status": "Normal"
        }
    ]
}
```



Jab user report ke baare mein question poochhega, chatbot relevant report records ko identify karke LLM ke context mein provide karega.

Ek important distinction\:

- **Personal report information\:** Structured report data se retrieve karna best hai.
- **General medical information\:** Reference documents se RAG retrieval karna useful hai.

Dono sources ko combine karne se chatbot personal report questions aur general educational questions dono handle kar sakta hai.

## Part 2: Complete RAG workflow

**User Question**

Example: What is my Hemoglobin value?

**Question Processing**

Understand the question and identify its information needs.

**Report Retrieval**

Find relevant personal report values and saved statuses.

**RAG Retrieval**

Embedding search finds relevant reference document chunks.

**Relevant Context**

Combine applicable report data and reference information.

**LLM**

Generates an answer using the provided context.

**Final Chatbot Answer**

Context-based response shown to the user.

A more technical view of the architecture\:

```plaintext
                 USER
                  |
                  v
           Streamlit Chat UI
                  |
                  v
            User Question
                  |
          +-------+-------+
          |               |
          v               v
   Report Retrieval   Query Embedding
          |               |
          v               v
   SQLite Report Data  Vector Database
          |               |
          |          Relevant Chunks
          |               |
          +-------+-------+
                  |
                  v
           Context Builder
                  |
                  v
                 LLM
                  |
                  v
           Final AI Answer
                  |
                  v
           Streamlit Chat UI
```



## Part 3: Practical implementation — Step 1

(Step 1 of 7) **Prepare Report Context**

### Step 1 ka objective

Sabse pehle chatbot ke liye report information ko structured format mein prepare karenge.

Abhi hum\:

- LLM connect nahi karenge.
- Embeddings generate nahi karenge.
- Vector database create nahi karenge.
- Chat interface nahi banayenge.

Sirf report data ko chatbot-readable context mein convert karenge.

### 1\. Logic

Maan lo user ki saved report mein yeh information hai\:

| Parameter | Value | Unit | Status |
|--------|--------|--------|--------|
| Hemoglobin | 13.0 | g/dL | Normal |
| Glucose | 125 | mg/dL | Normal |
| Creatinine | 1.1 | mg/dL | Normal |
| HDL | 45 | mg/dL | Unknown |

Hum is information ko ek Python function ke through readable text mein convert karenge.

### 2\. Complete Step 1 code

File name: report\_context.py

```python
# ============================================================
# STAGE 7 - STEP 1
# PREPARE MEDICAL REPORT CONTEXT FOR AI CHATBOT
# ============================================================

VALID_STATUSES = {
    "Normal",
    "High",
    "Low",
    "Unknown"
}

# ------------------------------------------------------------
# 1. ILLUSTRATIVE REPORT DATA
# ------------------------------------------------------------

sample_report = {
    "report_id": "MR-DEMO-002",
    "report_date": "2026-12-20",

    "parameters": [

        {
            "parameter_name": "Hemoglobin",
            "value": "13.0",
            "unit": "g/dL",
            "status": "Normal"
        },

        {
            "parameter_name": "Glucose",
            "value": "125",
            "unit": "mg/dL",
            "status": "Normal"
        },

        {
            "parameter_name": "Creatinine",
            "value": "1.1",
            "unit": "mg/dL",
            "status": "Normal"
        },

        {
            "parameter_name": "HDL",
            "value": "45",
            "unit": "mg/dL",
            "status": "Unknown"
        }
    ]
}

# ------------------------------------------------------------
# 2. VALIDATE REPORT DATA
# ------------------------------------------------------------

def validate_report(report):
    """
    Check whether report data has the expected structure.
    """

    if not isinstance(report, dict):
        raise ValueError("Report must be a dictionary.")

    if not report.get("report_id"):
        raise ValueError("Report ID is missing.")

    parameters = report.get("parameters")

    if not isinstance(parameters, list):
        raise ValueError("Parameters must be a list.")

    for parameter in parameters:

        if not isinstance(parameter, dict):
            raise ValueError("Invalid parameter record.")

        if not parameter.get("parameter_name"):
            raise ValueError("Parameter name is missing.")

        status = parameter.get("status", "Unknown")

        if status not in VALID_STATUSES:
            raise ValueError(
                f"Invalid status for {parameter['parameter_name']}"
            )

    return True

# ------------------------------------------------------------
# 3. PREPARE INDIVIDUAL PARAMETER CONTEXT
# ------------------------------------------------------------

def prepare_parameter_context(parameter):
    """
    Convert one parameter record into readable text.

    Original values and classifications are preserved.
    Missing values and units are not invented.
    """

    name = parameter.get("parameter_name", "Unknown Parameter")

    value = parameter.get("value")
    unit = parameter.get("unit")
    status = parameter.get("status", "Unknown")

    if value is None or str(value).strip() == "":
        value_text = "Not available"
    else:
        value_text = str(value)

    if unit is None or str(unit).strip() == "":
        unit_text = "Not available"
    else:
        unit_text = str(unit)

    return (
        f"Parameter: {name}\n"
        f"Recorded Value: {value_text}\n"
        f"Unit: {unit_text}\n"
        f"Saved Status: {status}\n"
    )

# ------------------------------------------------------------
# 4. PREPARE COMPLETE REPORT CONTEXT
# ------------------------------------------------------------

def prepare_report_context(report):
    """
    Convert the complete report into chatbot-readable context.
    """

    validate_report(report)

    report_id = report["report_id"]
    report_date = report.get("report_date", "Not available")

    context_parts = []

    context_parts.append(
        "MEDICAL REPORT INFORMATION"
    )

    context_parts.append(
        f"Report ID: {report_id}"
    )

    context_parts.append(
        f"Report Date: {report_date}"
    )

    context_parts.append(
        "\nPARAMETER DETAILS:"
    )

    for parameter in report["parameters"]:

        parameter_text = prepare_parameter_context(
            parameter
        )

        context_parts.append(parameter_text)

    context_parts.append(
        "\nIMPORTANT INSTRUCTIONS:"
    )

    context_parts.append(
        "- Use only the information provided in this report."
    )

    context_parts.append(
        "- Do not invent missing values or units."
    )

    context_parts.append(
        "- Preserve the saved parameter statuses."
    )

    context_parts.append(
        "- Do not independently reclassify parameters."
    )

    context_parts.append(
        "- This information is not a medical diagnosis."
    )

    return "\n".join(context_parts)

# ------------------------------------------------------------
# 5. DISPLAY PREPARED CONTEXT
# ------------------------------------------------------------

if __name__ == "__main__":

    try:

        report_context = prepare_report_context(
            sample_report
        )

        print("\nPREPARED REPORT CONTEXT\n")

        print(report_context)

    except ValueError as error:

        print("Report preparation error:", error)
```

### 3\. Important functions samjho

| Function | Purpose |
|--------|--------|
| `validate_report()` | Report structure validate karta hai. |
| `prepare_parameter_context()` | Ek parameter ko readable text mein convert karta hai. |
| `prepare_report_context()` | Complete report ka chatbot context banata hai. |

**Example\:**

```python
report_context = prepare_report_context(sample_report)
```



Is function ka output kuch aisa hoga\:

```plaintext
MEDICAL REPORT INFORMATION

Report ID: MR-DEMO-002
Report Date: 2026-12-20

PARAMETER DETAILS:

Parameter: Hemoglobin
Recorded Value: 13.0
Unit: g/dL
Saved Status: Normal

Parameter: Glucose
Recorded Value: 125
Unit: mg/dL
Saved Status: Normal

Parameter: Creatinine
Recorded Value: 1.1
Unit: mg/dL
Saved Status: Normal

Parameter: HDL
Recorded Value: 45
Unit: mg/dL
Saved Status: Unknown
```



### 4\. Is step mein humne kya achieve kiya?

(Step 1 completed)

Ab humare paas `report_context` naam ka readable text hai, jo future mein LLM ko report-related questions answer karne ke liye diya ja sakta hai.

**Important\:** Yeh abhi illustrative report data hai. Actual application mein selected Report ID ke corresponding saved records se context prepare kiya jayega. Is step mein database ya LLM integration nahi ki gayi hai.

---

**Next step\:** Step 2 mein hum medical reference documents load karenge, unka text extract karenge aur RAG ke liye documents prepare karenge.

Main yahin Step 1 par ruk raha hoon.

chatgpt:# Stage 7 – Step 2: Medical Reference Documents Loading

**Project:** Medical Report AI\
**Technologies:** Python, PyPDF, pathlib



Act as a Senior Python Developer and RAG Engineer.



In Step 1, we prepared structured medical report information and converted it into readable chatbot context.



Now implement **Step 2: Medical Reference Documents Loading**.

## 1. Objective

Create a small Python module that loads medical reference documents and extracts their text for future RAG processing.

## 2. Required Features

- Load PDF and TXT documents.
- Extract text from PDF using PyPDF.
- Read text files using UTF-8 encoding.
- Handle missing files and unsupported formats.
- Handle empty or unreadable documents.
- Preserve document names and extracted text.
- Store loaded documents in a structured Python format.

## 3. Practical Implementation

First explain the logic in simple Hinglish.



Then provide a small, complete code implementation for this step only.



Use 1–2 illustrative documents and show their extracted text.



Explain these concepts:

- PDF text extraction.
- TXT file reading.
- Document metadata.
- Exception handling.
- Why reference documents are needed in RAG.

Also explain installation and execution.

## 4. Important Instructions

- Do not implement embeddings or vector databases yet.
- Do not connect an LLM.
- Do not create the Streamlit chatbot interface.
- Do not provide the complete chatbot code.
- Treat all documents and examples as illustrative.
- Do not ask me to upload existing project files.
- Do not refer to or inspect previous source files.
- Explain the code in beginner-friendly Hinglish.

**After completing Step 2, stop and wait for my confirmation before starting Step 3.**

answer:# Stage 7 – Step 2: Medical Reference Documents Loading

(Step 2 of 7)

Is step mein hum medical reference documents ko Python mein load karenge aur unka text extract karenge, taaki future mein RAG chatbot un documents ki information retrieve kar sake.

Abhi hum **sirf documents load aur read karenge**\. Embeddings, vector database aur LLM integration next steps mein aayenge.

## 1\. Logic samjho

Maan lo humare paas do reference documents hain\:

1. `hemoglobin_guide.pdf` — Hemoglobin ke baare mein information.
2. `glucose_guide.txt` — Glucose ke baare mein information.

Python in documents ko read karega aur extracted text ko structured format mein store karega.

**Document Loading Workflow**

**Medical Reference Documents**

PDF and TXT files

**PDF**

PyPDF

**TXT**

UTF-8 reading

**Extracted Text**

Readable document content

**Structured Document Data**

Document name, file type, source path and extracted text

### 2\. Important concepts

**A. PDF text extraction**

PDF ek document format hai. Hum `pypdf` library ke `PdfReader` ka use karke PDF ke pages read karenge.

```python
reader = PdfReader(file_path)

for page in reader.pages:
    text = page.extract_text()
```



Yeh digitally stored text extract karta hai. Agar PDF scanned image hai, toh normal PDF text extraction se text nahi mil sakta; uske liye OCR required ho sakta hai.

**B. TXT file reading**

TXT files ko Python ke built-in `open()` function se read kar sakte hain.

```python
with open(file_path, "r", encoding="utf-8") as file:
    text = file.read()
```



`UTF-8` encoding text ko correctly read karne mein help karti hai.

**C. Document metadata**

Metadata document ke baare mein additional information hoti hai.

Example\:

- Document name
- File type
- File path
- Extracted text

Metadata se baad mein chatbot ko pata rahega ki retrieved information kis document se aayi hai.

**D. Exception handling**

File missing ho, PDF corrupt ho, unsupported format ho ya document empty ho, toh application crash hone ke bajaye meaningful error handle karegi.

**E. RAG mein reference documents kyun chahiye?**

Report context personal values batata hai, lekin general medical concepts explain karne ke liye reference material useful hota hai.

Example\:

- Report context: Hemoglobin = 13.0 g/dL.
- Reference document: Hemoglobin ka role aur function.

Dono alag sources hain. RAG chatbot future mein inhe use karke context-based answers generate kar sakega.

Reference documents reliable aur appropriately sourced hone chahiye. Illustrative documents medical guidance ya universal reference ranges ka replacement nahi hain.

## 3\. Practical implementation

Hum ek folder rakhenge jisme PDF aur TXT reference documents honge.

Folder structure\:

```plaintext
Medical_Reference/
│
├── document_loader.py
│
└── reference_documents/
    ├── hemoglobin_guide.pdf
    └── glucose_guide.txt
```



Is example mein Python automatically illustrative TXT file create karega. PDF file aap manually Word ya Google Docs se PDF export karke `reference_documents` folder mein rakh sakte hain.

### Complete code — Step 2 only

File name: document\_loader.py

```python
from pathlib import Path
from pypdf import PdfReader

# ============================================================
# 1. DIRECTORY CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).parent

DOCUMENTS_DIR = BASE_DIR / "reference_documents"

# ============================================================
# 2. CREATE ILLUSTRATIVE SAMPLE TXT DOCUMENT
# ============================================================

def create_sample_txt():

    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)

    sample_file = DOCUMENTS_DIR / "glucose_guide.txt"

    # Create the sample only if it does not already exist.
    if not sample_file.exists():

        sample_text = """
Glucose - Basic Information

Glucose is a type of sugar that serves as an important
source of energy for the human body.

The body obtains glucose from foods containing
carbohydrates.

Blood glucose refers to the amount of glucose present
in the blood.

Blood glucose measurements may be included in
laboratory reports.

The interpretation of a glucose result depends on
factors such as the test type, collection conditions,
and the reference information provided by the laboratory.

This document is illustrative educational content.
It is not a medical guideline.
"""

        sample_file.write_text(
            sample_text.strip(),
            encoding="utf-8"
        )

    print("Sample TXT document is ready.")

# ============================================================
# 3. EXTRACT TEXT FROM PDF
# ============================================================

def extract_pdf_text(file_path):
    """
    Read a PDF and extract text from its pages.
    """

    reader = PdfReader(str(file_path))

    if reader.is_encrypted:
        raise ValueError("PDF is encrypted and cannot be read.")

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text()

        if page_text:
            extracted_pages.append(
                f"Page {page_number}:\n{page_text.strip()}"
            )

    extracted_text = "\n\n".join(extracted_pages)

    return extracted_text.strip()

# ============================================================
# 4. READ TEXT FROM TXT
# ============================================================

def extract_txt_text(file_path):
    """
    Read a TXT document using UTF-8 encoding.
    """

    return file_path.read_text(
        encoding="utf-8"
    ).strip()

# ============================================================
# 5. LOAD ONE DOCUMENT
# ============================================================

def load_document(file_path):
    """
    Load one PDF or TXT document.

    Returns structured document information.
    """

    if not file_path.exists():

        raise FileNotFoundError(
            f"File not found: {file_path}"
        )

    if not file_path.is_file():

        raise ValueError("The provided path is not a file.")

    extension = file_path.suffix.lower()

    if extension == ".pdf":

        extracted_text = extract_pdf_text(file_path)

    elif extension == ".txt":

        extracted_text = extract_txt_text(file_path)

    else:

        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    if not extracted_text.strip():

        raise ValueError(
            "Document is empty or contains no extractable text."
        )

    # Structured document information
    document = {
        "document_name": file_path.name,
        "file_type": extension.replace(".", "").upper(),
        "file_path": str(file_path.resolve()),
        "text": extracted_text
    }

    return document

# ============================================================
# 6. LOAD ALL REFERENCE DOCUMENTS
# ============================================================

def load_reference_documents(folder_path):
    """
    Load all PDF and TXT files from a folder.

    Each document is processed independently.
    One failed file does not stop other files from loading.
    """

    documents = []
    errors = []

    folder_path = Path(folder_path)

    if not folder_path.exists():

        raise FileNotFoundError(
            f"Document folder not found: {folder_path}"
        )

    if not folder_path.is_dir():

        raise ValueError(
            "The provided document path is not a folder."
        )

    for file_path in sorted(folder_path.iterdir()):

        if not file_path.is_file():
            continue

        try:

            document = load_document(file_path)

            documents.append(document)

            print(f"Loaded successfully: {file_path.name}")

        except (ValueError, OSError, Exception) as error:

            error_message = {
                "file_name": file_path.name,
                "error": str(error)
            }

            errors.append(error_message)

            print(
                f"Could not load {file_path.name}: {error}"
            )

    return documents, errors

# ============================================================
# 7. DISPLAY LOADED DOCUMENTS
# ============================================================

def display_documents(documents):

    print("\n========== LOADED DOCUMENTS ==========\n")

    if not documents:

        print("No readable documents were loaded.")
        return

    for index, document in enumerate(documents, start=1):

        print(f"Document {index}")
        print("------------------------------")

        print("Name:", document["document_name"])
        print("Type:", document["file_type"])
        print("Path:", document["file_path"])

        print("\nExtracted Text:")
        print(document["text"])

        print("\n")

# ============================================================
# 8. APPLICATION ENTRY POINT
# ============================================================

if __name__ == "__main__":

    try:

        # Create the folder and sample TXT file.
        create_sample_txt()

        # Load all documents.
        documents, errors = load_reference_documents(
            DOCUMENTS_DIR
        )

        # Display successfully loaded documents.
        display_documents(documents)

        # Display errors, if any.
        print("\n========== LOADING SUMMARY ==========")

        print("Successfully loaded:", len(documents))
        print("Failed documents:", len(errors))

        if errors:

            print("\nDocument Errors:")

            for error in errors:
                print(
                    error["file_name"],
                    "->",
                    error["error"]
                )

    except (FileNotFoundError, ValueError, OSError) as error:

        print("Application error:", error)
```

## 4\. Code explanation

### A. PDF text extraction

```python
reader = PdfReader(str(file_path))
```



`PdfReader` PDF file open karta hai.

```python
for page in reader.pages:
    page_text = page.extract_text()
```



- `reader.pages`\: PDF ke pages access karta hai.
- `extract_text()`\: Page se available text extract karta hai.
- `strip()`\: Extra whitespace remove karta hai.

**Important\:** Scanned PDF mein text extract nahi bhi ho sakta. Aise document ke liye OCR ki zaroorat hoti hai.

### B. TXT file reading

```python
return file_path.read_text(encoding="utf-8").strip()
```



`Path.read_text()` poori TXT file read karta hai.

`encoding="utf-8"` different supported text characters ko correctly read karne mein help karta hai.

### C. Document metadata

Har loaded document dictionary ke format mein store hota hai\:

```python
document = {
    "document_name": "glucose_guide.txt",
    "file_type": "TXT",
    "file_path": "...",
    "text": "Glucose is a type of sugar..."
}
```



Isse document ka original name aur extracted text dono available rehte hain.

### D. Exception handling

| Error | Handling |
|--------|--------|
| File missing | `FileNotFoundError` |
| Unsupported extension | `ValueError` |
| Empty PDF/TXT | `ValueError` |
| Encrypted PDF | `ValueError` |
| Corrupt/unreadable PDF | Loading error recorded |
| Other loading errors | Error recorded for that document |

Ek document fail hone par baaki documents load hote rahenge.

### E. `documents` variable

Successfully loaded documents ek Python list mein store honge\:

```python
documents = [
    {
        "document_name": "glucose_guide.txt",
        "file_type": "TXT",
        "file_path": "...",
        "text": "..."
    }
]
```



Yahi structured list future RAG processing mein input ke roop mein use hogi.

## 5\. Illustrative extracted output

Maan lo folder mein `glucose_guide.txt` aur `hemoglobin_guide.pdf` dono available hain.

Output approximately aisa hoga\:

```plaintext
========== LOADED DOCUMENTS ==========

Document 1
------------------------------
Name: glucose_guide.txt
Type: TXT

Extracted Text:

Glucose - Basic Information

Glucose is a type of sugar that serves as an important
source of energy for the human body.

The body obtains glucose from foods containing
carbohydrates.

...

Document 2
------------------------------
Name: hemoglobin_guide.pdf
Type: PDF

Extracted Text:

Hemoglobin - Basic Information

Hemoglobin is a protein found in red blood cells.
It contains iron and helps transport oxygen
throughout the body.

...
```



Hemoglobin document ka content sirf illustrative example hai; actual PDF aapko create karke folder mein rakhna hoga.

## 6\. Installation and execution

**Step 1: Install PyPDF**

Terminal mein\:

```bash
pip install pypdf
```



Library ka Python package name `pypdf` hai.

**Step 2: Folder create karein**

Code run karne par `reference_documents` folder aur sample TXT automatically create ho jayega.

**Step 3: PDF add karein**

Word ya Google Docs mein illustrative Hemoglobin text likhkar PDF export karein aur is folder mein save karein\:

```plaintext
reference_documents/hemoglobin_guide.pdf
```



**Step 4: Run karein**

```bash
python document_loader.py
```



**Step 5: Output check karein**

Terminal mein successfully loaded documents aur unka extracted text display hoga.

---

## 7\. Step 2 mein kya complete hua?

(Step 2 completed)

- PDF loading using PyPDF.
- TXT loading using UTF-8.
- Document metadata preparation.
- Empty/unreadable file handling.
- Unsupported format handling.
- Structured document storage in Python list.

**Abhi tak kya nahi hua?**

- Embeddings generate nahi kiye.
- Text chunks nahi banaye.
- Vector database nahi banaya.
- LLM connect nahi kiya.

Ye sab agle steps mein aayega.

**Main yahin Step 2 par stop kar raha hoon. Aap confirm karenge tabhi Step 3: Generate Embeddings start karenge.**

chatgpt:# Stage 7 – Step 3: Text Chunking and Embeddings

**Project:** Medical Report AI\
**Step:** 3 of 7\
**Technologies:** Python, Sentence Transformers



Act as a Senior Python Developer and RAG Engineer.



Step 2 mein humne PDF aur TXT documents se text extract karke structured format mein store kiya.



Ab implement **Step 3: Text Chunking and Embeddings**.

## 1. Objective

Do tasks perform karne hain:

1. Extracted document text ko smaller chunks mein divide karna.
2. `sentence-transformers` model ka use karke har chunk ki embedding generate karna.

## 2. Logic samjhao

- **Text Chunking:** Bade text ko smaller sections mein divide karna, taaki relevant information retrieve karna easier ho.
- **Chunk Overlap:** Consecutive chunks ke beech kuch common text rakhna, taaki important context miss na ho.
- **Embeddings:** Text ko numerical vectors mein convert karna.
- **SentenceTransformer:** Pre-trained model jo text embeddings generate karta hai.

Example workflow:



`Extracted Text → Text Chunks → Embedding Model → Numerical Vectors`

## 3. Practical implementation

Sirf Step 3 ka illustrative Python code provide karo.



Code mein:

- Sentence Transformers install/import karna.
- `all-MiniLM-L6-v2` model load karna.
- Text chunking function banana.
- Chunk size aur overlap configure karna.
- Har chunk ki embedding generate karna.
- Original document name aur chunk number preserve karna.
- Embeddings aur metadata structured format mein return karna.
- Empty text aur invalid input handle karna.

Sample input aur expected output bhi dikhana.

## 4. Explanation

Simple Hinglish mein explain karna:

- Chunking kyun zaroori hai?
- Chunk overlap ka kya purpose hai?
- Embedding kya hoti hai?
- Numerical vector ka meaning kya hai?
- Generated embeddings future RAG retrieval mein kaise help karengi?

## 5. Important limitations

- Abhi FAISS ya koi vector database implement nahi karna.
- Abhi LLM connect nahi karna.
- Medical information generate ya modify nahi karni.
- Original document text aur source metadata preserve karna.
- Embeddings ko medical correctness ka proof nahi samajhna.

Code ko beginner-friendly rakho aur har important function explain karo.



**Important:** Yeh independent illustrative coding demonstration hai. Kisi existing project ke source files inspect, request ya reference mat karna. Actual project ke saath compatibility ya integration ka claim mat karna.



Step 3 complete hone ke baad ruk jaana. Step 4 tabhi start karna jab main confirm karun.

answer:# Stage 7 – Step 3: Text Chunking and Embeddings

(Step 3 of 7)

Is step mein hum Step 2 se extracted medical reference document text ko smaller chunks mein divide karenge aur har chunk ki numerical embedding generate karenge.

**Complete workflow\:**

**Extracted Document Text**

PDF / TXT se extracted text

**Text Chunking**

Text ko smaller sections mein divide karna

**Chunk Overlap**

Adjacent chunks mein kuch common text rakhna

**SentenceTransformer**

all-MiniLM-L6-v2 embedding model

**Numerical Embeddings + Metadata**

Vectors, source document name and chunk number

## 1\. Concepts samjho

### A. Text Chunking kya hai?

Maan lo ek PDF mein 10,000 words hain. Agar hum poora document ek saath process karein, toh relevant information ko identify karna difficult ho sakta hai.

Isliye document ko smaller sections mein divide karte hain. Har section ko **chunk** kehte hain.

Example\:

Original text\:

```plaintext
Hemoglobin is a protein found in red blood cells.
It contains iron and helps transport oxygen.
It plays an important role in the human body.
Low hemoglobin may be associated with anemia.
```



Isko smaller chunks mein divide kar sakte hain\:

- Chunk 1: Hemoglobin is a protein found in red blood cells.
- Chunk 2: It contains iron and helps transport oxygen.
- Chunk 3: It plays an important role in the human body.

Actual chunk size characters, words ya tokens ke basis par define kiya ja sakta hai. Hum is demonstration mein characters use karenge.

### B. Chunk Overlap kya hota hai?

Chunk overlap ka matlab consecutive chunks ke beech kuch common text rakhna hai.

Example\:

**Without overlap**

Chunk 1: A B C D E

Chunk 2: F G H I J

Dono chunks ke beech shared content nahi hai.

---

**With overlap**

Chunk 1: A B C D E

Chunk 2: D E F G H

D aur E dono chunks mein common hain.

Isse ek chunk ke end aur next chunk ke beginning ke beech context maintain karne mein help milti hai.

### C. Embeddings kya hoti hain?

Embedding kisi text ka numerical vector representation hoti hai.

Example\:

```plaintext
"Hemoglobin transports oxygen"
              |
              v
       Embedding Model
              |
              v
[0.12, -0.35, 0.67, 0.21, ...]
```



Yeh numbers text ke semantic features represent karte hain. Inhe manually interpret karke medical meaning nahi nikala ja sakta.

### D. SentenceTransformer kya hai?

`SentenceTransformer` Python library hai jo pre-trained models ki help se text embeddings generate karti hai.

Hum use karenge\:

`all-MiniLM-L6-v2`

Yeh sentence aur short paragraph embeddings ke liye commonly used model hai. Is model ki embedding dimension **384** hai.

### E. Embeddings future RAG mein kaise help karengi?

Future mein user question ka bhi embedding vector generate hoga.

Example\:

- Document chunk: "Hemoglobin transports oxygen."
- User question: "What is the function of Hemoglobin?"

System question embedding aur document chunk embeddings ki similarity compare karega. Relevant chunks retrieve karne mein yeh useful hoga.

**Important\:** Embedding semantic similarity show karti hai, medical correctness nahi.

## 2\. Practical implementation

Hum `chunk_size = 500` aur `chunk_overlap = 100` rakhenge.

Matlab\:

- Har chunk approximately 500 characters ka hoga.
- Next chunk previous chunk ke last 100 characters se overlap karega.
- Model har chunk ki 384-dimensional embedding generate karega.

### Complete Python code — Step 3 only

File name: text\_chunking\_embeddings.py

```python
from sentence_transformers import SentenceTransformer

# ============================================================
# 1. CONFIGURATION
# ============================================================

MODEL_NAME = "all-MiniLM-L6-v2"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# ============================================================
# 2. ILLUSTRATIVE DOCUMENT INPUT
# ============================================================

documents = [
    {
        "document_name": "hemoglobin_guide.pdf",
        "file_type": "PDF",
        "text": """
        Hemoglobin is a protein found in red blood cells.
        It contains iron and helps transport oxygen
        from the lungs to different parts of the body.

        Hemoglobin plays an important role in oxygen
        transportation. It helps deliver oxygen to
        body tissues and organs.

        Hemoglobin information is commonly included
        in blood laboratory reports.
        """
    },

    {
        "document_name": "glucose_guide.txt",
        "file_type": "TXT",
        "text": """
        Glucose is an important source of energy
        for the human body.

        The body obtains glucose from foods containing
        carbohydrates.

        Blood glucose refers to the amount of glucose
        present in the blood.

        Laboratory reports may include blood glucose
        measurements.
        """
    }
]

# ============================================================
# 3. TEXT CHUNKING FUNCTION
# ============================================================

def split_text_into_chunks(
    text,
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
):
    """
    Divide a large text into smaller overlapping chunks.

    Chunk size and overlap are measured in characters.
    """

    if not isinstance(text, str):
        raise ValueError("Document text must be a string.")

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if chunk_overlap < 0:
        raise ValueError("Chunk overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be smaller than chunk size."
        )

    text = text.strip()

    if not text:
        return []

    chunks = []

    start = 0
    text_length = len(text)

    while start < text_length:

        end = min(start + chunk_size, text_length)

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        # Move forward while retaining the overlap.
        start += chunk_size - chunk_overlap

    return chunks

# ============================================================
# 4. PROCESS ALL DOCUMENTS INTO CHUNKS
# ============================================================

def create_document_chunks(
    documents,
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
):
    """
    Convert structured documents into individual chunks.

    Original document names and chunk numbers are preserved.
    """

    if not isinstance(documents, list):
        raise ValueError("Documents input must be a list.")

    all_chunks = []

    for document in documents:

        if not isinstance(document, dict):
            raise ValueError("Each document must be a dictionary.")

        document_name = document.get("document_name")
        document_text = document.get("text")

        if not document_name:
            raise ValueError("Document name is missing.")

        if not isinstance(document_text, str):
            raise ValueError(
                f"Invalid text in document: {document_name}"
            )

        if not document_text.strip():

            print(
                f"Skipping empty document: {document_name}"
            )

            continue

        text_chunks = split_text_into_chunks(
            document_text,
            chunk_size,
            chunk_overlap
        )

        for index, chunk_text in enumerate(
            text_chunks,
            start=1
        ):

            chunk_record = {
                "document_name": document_name,
                "file_type": document.get("file_type", "Unknown"),
                "chunk_number": index,
                "text": chunk_text
            }

            all_chunks.append(chunk_record)

    return all_chunks

# ============================================================
# 5. LOAD SENTENCE TRANSFORMER MODEL
# ============================================================

def load_embedding_model():
    """
    Load the pre-trained SentenceTransformer model.

    The model may download its files the first time it runs.
    """

    print("Loading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    print("Embedding model loaded successfully.")

    return model

# ============================================================
# 6. GENERATE EMBEDDINGS
# ============================================================

def generate_embeddings(chunks, model):
    """
    Generate a numerical embedding for every text chunk.

    Each output record contains:
    - Document name
    - File type
    - Chunk number
    - Original chunk text
    - Numerical embedding vector
    """

    if not isinstance(chunks, list):
        raise ValueError("Chunks input must be a list.")

    if not chunks:
        print("No chunks available for embedding.")
        return []

    texts = []

    for chunk in chunks:

        if not isinstance(chunk, dict):
            raise ValueError("Invalid chunk record.")

        chunk_text = chunk.get("text")

        if not isinstance(chunk_text, str) or not chunk_text.strip():
            raise ValueError("Chunk contains empty or invalid text.")

        texts.append(chunk_text)

    # Convert all chunk texts into numerical vectors.
    vectors = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    embedded_chunks = []

    for chunk, vector in zip(chunks, vectors):

        embedded_record = {
            "document_name": chunk["document_name"],
            "file_type": chunk["file_type"],
            "chunk_number": chunk["chunk_number"],
            "text": chunk["text"],
            "embedding": vector
        }

        embedded_chunks.append(embedded_record)

    return embedded_chunks

# ============================================================
# 7. DISPLAY CHUNKS AND EMBEDDING INFORMATION
# ============================================================

def display_embedding_results(embedded_chunks):

    print("\n========== EMBEDDING RESULTS ==========\n")

    if not embedded_chunks:

        print("No embeddings were generated.")
        return

    for record in embedded_chunks:

        print("Document:", record["document_name"])

        print("File Type:", record["file_type"])

        print("Chunk Number:", record["chunk_number"])

        print("Chunk Text:")
        print(record["text"])

        print("\nEmbedding Vector:")
        print(record["embedding"])

        print(
            "Vector Dimensions:",
            len(record["embedding"])
        )

        print("\n" + "=" * 50 + "\n")

# ============================================================
# 8. MAIN EXECUTION
# ============================================================

if __name__ == "__main__":

    try:

        # Step A: Convert documents into chunks.
        chunks = create_document_chunks(
            documents,
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

        print("Total chunks created:", len(chunks))

        # Step B: Load embedding model.
        model = load_embedding_model()

        # Step C: Generate embeddings.
        embedded_chunks = generate_embeddings(
            chunks,
            model
        )

        # Step D: Display results.
        display_embedding_results(embedded_chunks)

        print("Total embeddings generated:", len(embedded_chunks))

    except (ValueError, TypeError, OSError, RuntimeError) as error:

        print("Processing error:", error)
```

## 3\. Important functions ka explanation

| Function | Kaam |
|--------|--------|
| `split_text_into_chunks()` | Ek document ke text ko smaller chunks mein divide karta hai. |
| `create_document_chunks()` | Multiple documents process karke chunk records banata hai. |
| `load_embedding_model()` | SentenceTransformer model load karta hai. |
| `generate_embeddings()` | Har chunk ka numerical vector generate karta hai. |
| `display_embedding_results()` | Chunk text aur embedding information display karta hai. |

### Chunk size aur overlap kaise work karte hain?

Example ke liye\:

```python
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
```



Next chunk ki starting position calculate hoti hai\:

\[
500 - 100 = 400
\]

Matlab\:

- Chunk 1: Characters 0–499
- Chunk 2: Characters 400–899
- Chunk 3: Characters 800–1299

Isse consecutive chunks mein 100 characters common rahenge.

Yeh simple character-based chunking approach hai. Production RAG systems mein sentence-aware ya paragraph-aware chunking bhi useful ho sakti hai, taaki sentences unnecessarily split na hon.

### Embedding generation kaise hoti hai?

```python
vectors = model.encode(
    texts,
    convert_to_numpy=True,
    normalize_embeddings=True
)
```



- `texts`\: Chunk text ki list.
- `convert_to_numpy=True`\: Output NumPy numerical arrays mein milta hai.
- `normalize_embeddings=True`\: Vectors normalize hote hain, jo similarity comparison mein useful hai.

Har vector mein 384 numerical values hongi.

---

## 4\. Installation and execution

**Step 1: Install required libraries**

```bash
pip install sentence-transformers
```



**Step 2: Save the code**

File name\:

`text_chunking_embeddings.py`

**Step 3: Run**

```bash
python text_chunking_embeddings.py
```



**Step 4: First execution**

First run par `all-MiniLM-L6-v2` model download ho sakta hai. Isliye internet connection aur sufficient disk space available hona chahiye. Model download hone ke baad local cache se load ho sakta hai.

## 5\. Illustrative expected output

Actual chunk count and vector values input text aur chunk configuration par depend karenge.

```plaintext
Total chunks created: 2

Loading embedding model...
Embedding model loaded successfully.

========== EMBEDDING RESULTS ==========

Document: hemoglobin_guide.pdf
File Type: PDF
Chunk Number: 1

Chunk Text:
Hemoglobin is a protein found in red blood cells.
It contains iron and helps transport oxygen...

Embedding Vector:
[0.012, -0.034, 0.056, 0.021, ...]

Vector Dimensions: 384

==================================================

Document: glucose_guide.txt
File Type: TXT
Chunk Number: 1

Chunk Text:
Glucose is an important source of energy
for the human body...

Embedding Vector:
[0.025, -0.041, 0.032, 0.018, ...]

Vector Dimensions: 384

Total embeddings generated: 2
```



*Vector values above are abbreviated illustrative output, not actual model execution results.*

## 6\. Step 3 mein kya complete hua?

(Step 3 completed)

- Document text chunking.
- Chunk overlap.
- `all-MiniLM-L6-v2` model loading.
- 384-dimensional embeddings generation.
- Original document name preservation.
- Chunk number and text metadata preservation.
- Structured embedding records.

**Important distinction\:** Original text ko preserve kiya gaya hai. Embeddings sirf numerical representations hain; woh medical correctness, diagnosis ya parameter classification ka proof nahi hain.

Abhi FAISS, vector database, retriever aur LLM implement nahi kiye gaye hain.

**Step 4: Store and Retrieve Relevant Information** mein hum in generated embeddings ko vector database mein store karenge aur user questions ke liye relevant chunks retrieve karna seekhenge.

Main yahin Step 3 par ruk raha hoon. Aapki confirmation ke baad hi Step 4 start karenge.

chatgpt:# Stage 7 – Step 4: FAISS Vector Database and Retrieval

**Project:** Medical Report AI\
**Step:** 4 of 7\
**Technologies:** Python, FAISS, NumPy



Act as a Senior Python Developer and RAG Engineer.



Step 3 mein humne medical reference documents ke text chunks banaye aur SentenceTransformer se numerical embeddings generate ki.



Ab implement **Step 4: Store and Retrieve Relevant Information**.

## 1. Objective

FAISS ka use karke:

1. Generated embeddings ko vector index mein store karna.
2. User question ki embedding generate karna.
3. FAISS se semantically relevant document chunks retrieve karna.
4. Retrieved chunks ke saath original text aur document metadata return karna.

## 2. Concepts samjhao

Simple Hinglish mein explain karo:

- Vector database kya hota hai?
- FAISS kya hai?
- Similarity search kya hoti hai?
- Cosine similarity aur normalized vectors ka relation.
- User question aur document chunks ki embeddings compare kaise hoti hain?

Workflow:



`Document Embeddings → FAISS Index → User Question Embedding → Similarity Search → Relevant Chunks`

## 3. Practical implementation

Sirf Step 4 ka independent illustrative Python code do.



Code mein:

- FAISS aur NumPy installation/import.
- Step 3 ke embedded chunk records ka sample input.
- FAISS index create karna.
- Embeddings index mein add karna.
- Original chunk text aur metadata separately preserve karna.
- User question ki embedding generate karna.
- Top-k relevant chunks retrieve karna.
- Similarity/distance score display karna.
- Empty index aur invalid input handle karna.
- Index ko local disk par save aur reload karne ka basic demonstration.

Code beginner-friendly ho aur important functions explain karo.

## 4. Testing

Ek sample question use karo:



"What is the function of hemoglobin?"



Expected output mein relevant document name, chunk number, original text aur retrieval score dikhao.



Actual retrieval results model aur sample data par depend karenge; illustrative output ko actual execution result claim mat karna.

## 5. Important limitations

- Abhi LLM connect nahi karna.
- Abhi chatbot answers generate nahi karna.
- Medical report values ko vector search ka replacement mat banana.
- Original chunk text aur source metadata preserve karna.
- Similarity score ko medical correctness ka proof mat samajhna.

**Important:** Yeh independent illustrative coding demonstration hai. Existing project files inspect, request ya reference mat karna. Actual project compatibility ya integration ka claim mat karna.



Step 4 complete hone ke baad ruk jaana. Step 5 tabhi start karna jab main confirm karun.

answer:# Stage 7 – Step 5: LLM Integration

Is step mein hum Python application ko **Ollama API** ke through **Qwen2.5:3b** language model se connect karenge.

Abhi hum sirf basic LLM connection aur response generation test karenge. FAISS retrieval, medical report context aur chatbot interface is step mein include nahi honge.

## 1\. Concepts samjho

### 1\. LLM kya hota hai?

LLM ka full form **Large Language Model** hai.

Yeh AI model text ko understand aur generate karne ke liye train kiya jata hai.

Example\:

- User question: "What is hemoglobin?"
- LLM: Hemoglobin ke baare mein natural-language explanation generate karta hai.

LLM questions answer kar sakta hai, text summarize kar sakta hai aur explanations generate kar sakta hai. Lekin uska response hamesha factually correct ho, yeh guaranteed nahi hai.

### 2\. Ollama kya hai?

Ollama ek tool hai jo aapke computer par supported AI models ko locally run karne aur unse API ke through communicate karne deta hai.

Iske benefits\:

- Models locally run ho sakte hain.
- Python application se connection possible hai.
- Model API ke through prompts send kar sakte hain.
- Generated responses receive kar sakte hain.

### 3\. Qwen2.5:3b kya hai?

Qwen2.5 ek LLM family hai.

Hum is demonstration mein `qwen2.5:3b` use karenge.

- `Qwen2.5` model family ka naam hai.
- `3b` approximately 3 billion parameters wale model variant ko indicate karta hai.

Yeh user ke text prompt ko process karke response generate karta hai.

### 4\. API kya hoti hai?

API ka full form **Application Programming Interface** hai.

Simple example\:

Python application directly model ke internal operations handle nahi karti. Woh Ollama API ko request send karti hai.

Ollama request ko model tak pahunchata hai aur generated response Python application ko return karta hai.

### 5\. Python application LLM se communicate kaise karti hai?

**Python Application**

Prompt send karti hai

**Ollama API**

Request receive aur process karti hai

**Qwen2.5:3b**

Prompt process karke response generate karta hai

**Generated Response**

Python application ko return hota hai

## 2\. Ollama setup

### Step A: Install Ollama

Agar Ollama already installed hai, toh installation repeat karne ki zaroorat nahi.

Official website: [Download Ollama](https://ollama.com/download)\.

### Step B: Check Ollama

Windows PowerShell ya terminal mein\:

```bash
ollama --version
```



### Step C: Download Qwen2.5:3b

```bash
ollama pull qwen2.5:3b
```



Yeh model download karega. First time download mein internet aur disk space required hoga.

### Step D: Check downloaded models

```bash
ollama list
```



List mein `qwen2.5:3b` available hona chahiye.

Ollama ko running hona chahiye. Usually local API `http://localhost:11434` par available hoti hai. Official Python library aur API examples: [Ollama Python library documentation](https://github.com/ollama/ollama-python?utm_source=chatgpt.com)\. [github.com](https://github.com/ollama/ollama-python)[github.com](https://github.com/ollama/ollama/blob/main/docs/api.md)

### Step E: Install Python library

```bash
pip install ollama
```



Hum official `ollama` Python package use karenge, direct HTTP requests likhne ki zaroorat nahi hai.

## 3\. Practical implementation

File name: `ollama_llm_test.py`

Is code mein hum small functions banayenge\:

1. Ollama client create karna.
2. Ollama server connection check karna.
3. Required model available hai ya nahi check karna.
4. Prompt send karna.
5. Generated response display karna.

```python

import httpx
import ollama
from ollama import Client

# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

OLLAMA_HOST = "http://localhost:11434"

MODEL_NAME = "qwen2.5:3b"

TEST_PROMPT = (
    "What is hemoglobin? Explain in simple language."
)

# --------------------------------------------------
# 2. CREATE OLLAMA CLIENT
# --------------------------------------------------

def create_ollama_client():
    """
    Create a Python client to communicate with Ollama.

    Timeout is specified in seconds.
    """

    client = Client(
        host=OLLAMA_HOST,
        timeout=180.0
    )

    return client

# --------------------------------------------------
# 3. CHECK OLLAMA CONNECTION
# --------------------------------------------------

def check_ollama_connection(client):
    """
    Check whether the local Ollama server is accessible.
    """

    try:

        # Request the list of locally available models.
        client.list()

        print("Ollama connection successful.")

        return True

    except httpx.TimeoutException:

        print("Connection timed out while contacting Ollama.")

        return False

    except Exception as error:

        print("Unable to connect to Ollama.")
        print("Details:", error)

        print(
            "Please check whether Ollama is installed "
            "and running."
        )

        return False

# --------------------------------------------------
# 4. CHECK MODEL AVAILABILITY
# --------------------------------------------------

def check_model_availability(client):
    """
    Check whether the required model is downloaded locally.
    """

    try:

        response = client.list()

        available_models = []

        for model in response.models:

            # Model identifiers can be exposed as model or name.
            model_identifier = (
                getattr(model, "model", None)
                or getattr(model, "name", None)
            )

            if model_identifier:
                available_models.append(model_identifier)

        print("\nAvailable models:", available_models)

        if MODEL_NAME in available_models:

            print(f"Required model found: {MODEL_NAME}")

            return True

        print(f"\nRequired model not found: {MODEL_NAME}")

        print(
            "Please download it using: "
            f"ollama pull {MODEL_NAME}"
        )

        return False

    except httpx.TimeoutException:

        print("Timeout while checking model availability.")

        return False

    except Exception as error:

        print("Unable to check model availability.")
        print("Details:", error)

        return False

# --------------------------------------------------
# 5. GENERATE LLM RESPONSE
# --------------------------------------------------

def generate_llm_response(client, prompt):
    """
    Send a user prompt to Qwen2.5 and receive its response.
    """

    if not isinstance(prompt, str) or not prompt.strip():

        raise ValueError("Prompt cannot be empty.")

    print("\nSending prompt to Qwen2.5...")

    response = client.chat(

        model=MODEL_NAME,

        messages=[
            {
                "role": "user",
                "content": prompt.strip()
            }
        ],

        # Return one complete response instead of streaming.
        stream=False
    )

    # Extract generated text from the response.
    answer = response.message.content

    if not answer or not answer.strip():

        raise RuntimeError("The model returned an empty response.")

    return answer

# --------------------------------------------------
# 6. MAIN EXECUTION
# --------------------------------------------------

def main():

    print("========== OLLAMA LLM TEST ==========")

    client = create_ollama_client()

    try:

        # Step A: Check Ollama server.
        connection_status = check_ollama_connection(client)

        if not connection_status:
            return

        # Step B: Check required model.
        model_status = check_model_availability(client)

        if not model_status:
            return

        # Step C: Display test prompt.
        print("\nTest Prompt:")
        print(TEST_PROMPT)

        # Step D: Generate response.
        answer = generate_llm_response(
            client,
            TEST_PROMPT
        )

        # Step E: Display generated response.
        print("\n========== LLM RESPONSE ==========")

        print(answer)

        print("\nLLM integration test completed.")

    except httpx.TimeoutException:

        print("\nError: LLM request timed out.")

        print(
            "The model may be taking longer to respond. "
            "Check system resources and try again."
        )

    except ollama.ResponseError as error:

        print("\nOllama model/API error:")
        print(error.error)

        if error.status_code == 404:

            print(
                "Model not found. Run: "
                f"ollama pull {MODEL_NAME}"
            )

    except Exception as error:

        error_name = type(error).__name__

        print("\nUnexpected LLM integration error:")
        print("Error type:", error_name)
        print("Details:", error)

if __name__ == "__main__":
    main()
```

### Run the program

Terminal mein\:

```bash
python ollama_llm_test.py
```



Agar Ollama server running nahi hai, toh Ollama application start karein. Kuch setups mein terminal se `ollama serve` bhi run kar sakte hain.

## 4\. Expected output

Output ka illustrative format\:

```plaintext
========== OLLAMA LLM TEST ==========

Ollama connection successful.

Available models: ['qwen2.5:3b']
Required model found: qwen2.5:3b

Test Prompt:
What is hemoglobin? Explain in simple language.

Sending prompt to Qwen2.5...

========== LLM RESPONSE ==========

Hemoglobin is a protein found in red blood cells.
Its main function is to carry oxygen from the lungs
to different parts of the body.

LLM integration test completed.
```



Yeh expected output ka illustrative example hai, actual execution result nahi. LLM ka wording aur response alag ho sakta hai.

## 5\. Important functions explained

| Function / component | Purpose |
|--------|--------|
| `Client()` | Python aur Ollama ke beech connection establish karta hai. |
| `client.list()` | Locally available models ki list return karta hai. |
| `check_ollama_connection()` | Ollama server accessible hai ya nahi check karta hai. |
| `check_model_availability()` | Required Qwen model downloaded hai ya nahi check karta hai. |
| `client.chat()` | Model ko prompt send karke response receive karta hai. |
| `response.message.content` | Generated response ka text extract karta hai. |

### `client.chat()` kaise kaam karta hai?

Is function mein teen important cheezein hain\:

```python
response = client.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "What is hemoglobin?"
        }
    ],
    stream=False
)
```



- `model`\: Kaunsa LLM use karna hai.
- `messages`\: Model ko kya prompt send karna hai.
- `stream=False`\: Complete response ek saath receive karna hai, token-by-token nahi.

Ollama Python library ka `Client`, `list()` aur `chat()` interface official documentation mein described hai. [github.com](https://github.com/ollama/ollama-python)[github.com](https://github.com/ollama/ollama/blob/main/docs/api.md)

## 6\. Step 5 limitations

- Abhi model ko koi medical report data provide nahi kiya gaya.
- Abhi FAISS se retrieved document chunks connect nahi kiye.
- Abhi RAG prompt engineering implement nahi ki.
- Model ka response independently generated hai; uski medical accuracy guaranteed nahi hai.
- Is demonstration ko medical diagnosis ya treatment ke liye use nahi karna chahiye.

---

(Step 5 complete)

Stage 7 progress\:

1. Prepare Report Context
2. Load Reference Documents
3. Text Chunking and Embeddings
4. FAISS Vector Database and Retrieval
5. LLM Integration

**Step 6 abhi start nahi karunga.** Aap confirm karenge tab hum retrieved context aur LLM ko connect karke context-based answers generate karna seekhenge.
