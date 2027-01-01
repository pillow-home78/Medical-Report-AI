
We are starting the practical coding implementation walkthrough for my existing MCA project, "Medical Report AI".


I want to start directly with the EasyOCR module, not general Python or Streamlit theory.


Act as a Senior Python Developer and OCR Engineer.

Project Context
My project is a Python-based Streamlit application that processes blood and laboratory medical reports.


EasyOCR is used for extracting text from medical report images. The extracted information is subsequently used for health parameter identification and analysis.

Stage 1: EasyOCR Implementation
Explain and demonstrate the following using practical Python code:

Importing and initializing EasyOCR.
Creating and reusing an OCR reader.
Reading an uploaded image using Python.
Passing an image to EasyOCR using readtext().
Understanding OCR output: bounding boxes, recognized text and confidence scores.
Extracting recognized text from OCR results.
Combining extracted lines into readable text.
Handling OCR errors and invalid inputs.
Filtering or reviewing low-confidence OCR results without silently discarding potentially important medical values.
Cleaning extracted text for further processing.
Practical Code Requirements
Provide complete, small and understandable Python code examples.
Use meaningful function names and explain each function.
Show how EasyOCR can be connected to a Streamlit file-upload workflow.
Include appropriate error handling.
Explain how OCR output can be passed to the next parameter-extraction stage.
Use realistic sample blood-report text for demonstrations.
Do not invent OCR accuracy percentages or claim that sample code has been tested.
Important Restrictions
Do not ask me to upload project files.
Do not claim that you inspected or modified my actual source code.
Do not provide generic Python theory unrelated to OCR.
Do not rebuild my entire application.
Clearly label the examples as illustrative implementation code.
Keep medical values and reference ranges as sample data, not universal medical standards.
At the end, provide a small practical OCR implementation example that brings the main steps together.


Stop after completing the EasyOCR stage. Do not proceed to parameter extraction until I ask.

Stage 1: EasyOCR Implementation for Medical Report AI
Project: Medical Report AI
Implementation area: OCR – Optical Character Recognition
Technology: Python, EasyOCR, Pillow, Streamlit

1. Understanding the OCR module
In Medical Report AI, EasyOCR is responsible for converting text present in medical report images into machine-readable text.

For example, a laboratory report may visually contain:

Sample Blood Test Report
ILLUSTRATIVE SAMPLE — NOT A MEDICAL REFERENCE

Test	Result	Unit	Reference Range
Hemoglobin	13.5	g/dL	12.0–16.0
WBC	7,500	cells/µL	4,000–11,000
RBC	4.8	million/µL	4.2–5.9
Platelets	250,000	cells/µL	150,000–450,000
Glucose	160	mg/dL	70–140
Illustrative values and ranges only. Actual laboratory ranges vary.

A human can read this report directly, but a Python application needs the text to be extracted first.

The OCR workflow is:

Uploaded medical report image

Image reading and preparation

EasyOCR – readtext()

Bounding boxes + recognized text + confidence

Extracted and cleaned text

Next stage: Parameter extraction

Important: OCR only recognizes text. It does not understand whether Hemoglobin is high or low, and it does not perform medical analysis. That happens in later processing stages.

All code below is illustrative implementation code. It is not claimed to be copied from, tested against, or verified in your actual project.

2. Importing and Initializing EasyOCR
2.1 Installing EasyOCR
If EasyOCR is already installed in your project environment, you do not need to install it again.

Otherwise, from your activated Python virtual environment:

pip install easyocr

Pillow is useful for image handling:

pip install pillow

2.2 Importing the library
import easyocr

This imports the EasyOCR package into your Python program.

You can then use its Reader class to initialize OCR.

2.3 Initializing the OCR reader
import easyocr

reader = easyocr.Reader(["en"])

Let's understand this:

easyocr.Reader() creates an OCR reader.
["en"] specifies English as the recognition language.
reader stores the initialized OCR object.
Why English?

Medical reports commonly use English names for parameters such as Hemoglobin, Platelets, Glucose and Creatinine. Your reader must be configured for the languages present in the documents you want to process.

What happens during initialization?
EasyOCR loads the recognition models and their required resources.

Depending on the installation and configuration, model files may need to be downloaded the first time.

The reader can use an available GPU or CPU.

For a CPU-only configuration:

reader = easyocr.Reader(
    ["en"],
    gpu=False
)

For Medical Report AI, CPU mode can be useful when GPU support is unavailable.

3. Creating and Reusing an OCR Reader
One important implementation decision is that you should not initialize EasyOCR repeatedly for every uploaded image.

Consider this approach:

def extract_text(image_path):

    reader = easyocr.Reader(["en"])

    results = reader.readtext(image_path)

    return results

The problem is that every function call creates a new reader and may reload model resources.

A better approach is to initialize the reader once and reuse it.

3.1 Reusable reader function
import easyocr

reader = None

def get_ocr_reader():

    global reader

    if reader is None:

        reader = easyocr.Reader(
            ["en"],
            gpu=False
        )

    return reader

Explanation
Initially, reader is None.
When get_ocr_reader() is called, Python checks whether a reader exists.
If not, it initializes EasyOCR.
It returns the reader.
Subsequent calls reuse the existing reader.
The global keyword allows the function to update the module-level variable.

This is one possible Python implementation pattern.

3.2 Reusing the reader in Streamlit
Streamlit provides st.cache_resource, which is useful for caching reusable resources such as OCR readers.

import streamlit as st
import easyocr

@st.cache_resource
def load_ocr_reader():

    return easyocr.Reader(
        ["en"],
        gpu=False
    )

Calling it:

reader = load_ocr_reader()

Why use st.cache_resource?

Streamlit reruns application code when users interact with widgets. Without reuse, model initialization could happen repeatedly.

Caching the reader helps avoid unnecessary reinitialization.

For a shared application, verify that the cached reader is safe to reuse across sessions and that its resource usage is appropriate.

Recommendation: For a Streamlit application, the cached-reader approach is a convenient pattern. Avoid creating a new EasyOCR reader inside every report-processing function.

4. Reading an Uploaded Medical Report Image
Before sending an image to EasyOCR, Python needs to read the uploaded file.

There are two common ways to do this:

Read an image from a file path.
Read an image directly from Streamlit's uploaded file object.
4.1 Reading an image using Pillow
Pillow is a Python library for opening and processing images.

from PIL import Image

image = Image.open("blood_report.png")

print(image.size)
print(image.mode)

Explanation:

Image.open() opens the image.
image.size returns its width and height.
image.mode tells us its colour mode, such as RGB or grayscale.
For OCR, we can convert the image into RGB:

image = image.convert("RGB")

This helps standardize the image representation before processing.

4.2 Reading an uploaded image in Streamlit
A Streamlit uploaded file is not automatically a normal image path. It is an uploaded file object.

We can read it using BytesIO:

import streamlit as st
from PIL import Image
from io import BytesIO

uploaded_file = st.file_uploader(
    "Upload Blood Report",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    image = Image.open(
        BytesIO(uploaded_file.getvalue())
    )

    image = image.convert("RGB")

    st.image(image, caption="Uploaded Report")

Explanation
Step 1

uploaded_file.getvalue()

Reads the uploaded file content as bytes.

Step 2

BytesIO(...)

Creates an in-memory file-like object from those bytes.

Step 3

Image.open(...)

Pillow opens the image from that in-memory object.

Step 4

image.convert("RGB")

Converts it into a consistent colour representation.

Step 5

st.image(image)

Displays the uploaded image in the Streamlit interface.

This approach avoids needing to save the image to disk just to read it.

4.3 Converting a Pillow image into a NumPy array
EasyOCR can receive an image as a NumPy array.

import numpy as np

image_array = np.array(image)

Now image_array contains the image's pixel data.

This is useful because EasyOCR can process NumPy image arrays directly.

5. Passing an Image to EasyOCR Using readtext()
The main EasyOCR function is:

reader.readtext()

Example:

import easyocr

reader = easyocr.Reader(["en"], gpu=False)

results = reader.readtext("blood_report.png")

Here:

reader is the initialized OCR reader.
"blood_report.png" is the image path.
readtext() performs text recognition.
results contains the detected text information.
We can also pass a NumPy array:

results = reader.readtext(image_array)

For a Streamlit-uploaded image, this avoids saving it to a temporary file.

5.1 Useful readtext() arguments
results = reader.readtext(
    image_array,
    detail=1,
    paragraph=False
)

Argument	Purpose
image_array	Input image
detail=1	Returns bounding boxes, text and confidence
paragraph=False	Keeps detected text regions as separate results
For medical reports, paragraph=False is useful because individual text regions can be reviewed separately.

If detail=0 is used, EasyOCR returns recognized text strings without the full bounding-box and confidence information.

Recommendation: Use detail=1 while developing and evaluating your OCR module so you can inspect confidence scores and detected regions.

6. Understanding EasyOCR Output
This is one of the most important parts of the OCR implementation.

EasyOCR generally returns each detection in the following structure:

[
    bounding_box,
    recognized_text,
    confidence_score
]

For example, an illustrative OCR result could look like this:

[
    [
        [[100, 50], [300, 50], [300, 80], [100, 80]],
        "Hemoglobin",
        0.98
    ],
    [
        [[320, 50], [380, 50], [380, 80], [320, 80]],
        "13.5",
        0.96
    ]
]

These are illustrative values, not output from an actual OCR execution.

Let's understand each part.

6.1 Bounding Boxes
A bounding box represents the location of recognized text within the image.

For example:

[
    [100, 50],
    [300, 50],
    [300, 80],
    [100, 80]
]

It represents four corner coordinates around a detected text region.

Conceptual bounding box
<svg viewBox="0 0 340 145" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="8" y="8" width="324" height="129" rx="8" fill="#94a3b8" opacity="0.08" /><path d="M54 40 L280 40 L280 91 L54 91 Z" fill="#16a34a" fill-opacity="0.09" stroke="#16a34a" stroke-width="2" /><circle cx="54" cy="40" r="3" fill="#16a34a" /><circle cx="280" cy="40" r="3" fill="#16a34a" /><circle cx="280" cy="91" r="3" fill="#16a34a" /><circle cx="54" cy="91" r="3" fill="#16a34a" /><text x="65" y="72" font-size="17" fill="currentColor">Hemoglobin</text><text x="54" y="28" font-size="10" fill="#16a34a">Top-left</text><text x="280" y="108" text-anchor="middle" font-size="10" fill="#16a34a">Bottom-right</text></svg>
Illustration of a text region enclosed by a quadrilateral bounding box.

Why is this useful?

It tells us where the text was found.
It helps identify the position of a parameter name or value.
It can help investigate reading-order and table-layout problems.
It can support visual debugging of OCR results.
A medical report often uses columns, so spatial information can be important when later trying to associate a parameter with its value and reference range.

6.2 Recognized Text
This is the actual text recognized by EasyOCR.

Example:

text = "Hemoglobin"

Or:

text = "13.5"

EasyOCR does not automatically know that 13.5 belongs to Hemoglobin. It only recognizes a text region.

Associating names, values, units and reference ranges belongs to a later parameter-extraction stage.

6.3 Confidence Score
The confidence score indicates how confident the OCR recognition model is about a detected text result.

For example:

0.98

This is a confidence score, not a guaranteed probability that the recognized medical value is correct.

Consider these illustrative detections:

Recognized text	Confidence
Hemoglobin	0.98
13.5	0.96
Platelets	0.91
250,000	0.62
Creatinine	0.43
A lower confidence score indicates that the detection deserves closer review.

However, a high score does not guarantee correctness. For example, OCR might confidently recognize 8.0 when the original value is 3.0.

For Medical Report AI: Confidence scores should be used as review signals, not as medical validation.

7. Extracting Recognized Text from OCR Results
Once readtext() returns its results, we can extract the recognized text.

Recall the output structure:

[
    bounding_box,
    recognized_text,
    confidence_score
]

The recognized text is at index 1.

7.1 Basic extraction
extracted_text = []

for result in results:

    text = result[1]

    extracted_text.append(text)

Now extracted_text contains the recognized text strings.

Example:

[
    "Hemoglobin",
    "13.5",
    "WBC",
    "7500",
    "Platelets",
    "250000"
]

Why use a loop?
EasyOCR can return many detected regions.

The loop processes each result and extracts its recognized text.

7.2 Using a list comprehension
The same operation can be written more compactly:

extracted_text = [
    result[1]
    for result in results
]

Both approaches achieve the same basic purpose.

For learning and debugging, the regular for loop is often easier to understand.

8. Combining Extracted Lines into Readable Text
After extraction, the text is stored as individual strings in a list.

For further processing, we often need to combine them into one readable string.

8.1 Using join()
readable_text = "\n".join(extracted_text)

print(readable_text)

Illustrative output:

Hemoglobin
13.5
WBC
7500
Platelets
250000
What does "\n" mean?
\n represents a newline character.

It places each detected text item on a separate line.

We can also use a space:

readable_text = " ".join(extracted_text)

Output:

Hemoglobin 13.5 WBC 7500 Platelets 250000
Which is better for medical reports?
For an initial OCR text representation, newline separation is generally easier to inspect.

It preserves the fact that separate text regions were detected.

However, it does not guarantee that the original table structure has been reconstructed correctly.

For example, EasyOCR may recognize a report's parameter name and numerical value as separate detections. The next processing stage will need to associate them correctly.

9. Reviewing Low-Confidence OCR Results
This is particularly important for medical documents because a small recognition error can change the meaning of a numerical result.

For example:

13.5 might be recognized as I3.5.
250000 might be recognized as 25000.
3.0 might be recognized as 8.0.
mg/dL might be recognized incorrectly.
We should not silently discard low-confidence detections.

9.1 Setting a review threshold
For demonstration, let's use:

CONFIDENCE_THRESHOLD = 0.50

This is an illustrative review threshold. It is not an established accuracy measure or a medically validated cutoff.

9.2 Flagging low-confidence results
CONFIDENCE_THRESHOLD = 0.50

for result in results:

    bounding_box = result[0]
    text = result[1]
    confidence = result[2]

    if confidence < CONFIDENCE_THRESHOLD:

        print("Needs review:", text)

    else:

        print("Recognized:", text)

The problem with this example is that it only prints a review message. We also want to preserve every detection.

A better approach:

def review_ocr_results(results, threshold=0.50):

    reviewed_results = []

    for result in results:

        bounding_box, text, confidence = result

        reviewed_results.append({
            "text": text,
            "confidence": float(confidence),
            "bounding_box": bounding_box,
            "review_required": confidence < threshold
        })

    return reviewed_results

Example of the resulting structure:

[
    {
        "text": "Hemoglobin",
        "confidence": 0.98,
        "review_required": False
    },
    {
        "text": "250000",
        "confidence": 0.42,
        "review_required": True
    }
]

The example omits the bounding-box coordinates for readability; the function retains them.

9.3 Why flag instead of deleting?
Suppose OCR recognizes a platelet value with a confidence score of 0.42.

If we delete the detection, we may lose an important medical value.

If we preserve it and mark it for review:

The original OCR result remains available.
The application can display a warning.
A user or reviewer can inspect the original image.
Later processing can avoid treating the uncertain value as verified.
Illustrative OCR review table

Detected text	Confidence	Review
Hemoglobin	0.98	(No flag)
13.5	0.96	(No flag)
Platelets	0.91	(No flag)
250000	0.42	(Review)
The confidence threshold shown is only an example. A high-confidence result can still be incorrect.

Important design principle: A low-confidence OCR detection should not automatically become Unknown as a medical classification at this stage. OCR confidence and health parameter classification are different concepts. The next stage must decide whether the extracted information is sufficiently reliable for analysis.

10. Cleaning Extracted OCR Text
OCR output can contain unnecessary spaces, blank lines and formatting inconsistencies.

For example, raw OCR text might look like this:

   MEDICAL LABORATORY REPORT

Hemoglobin     13.5   g/dL

WBC      7500 cells/uL

Platelets   250000
We can clean some formatting issues before sending the text to the next stage.

10.1 Importing the regular expression module
import re

The re module supports pattern-based text processing.

10.2 Creating a text-cleaning function
import re

def clean_ocr_text(text):

    # Remove unnecessary spaces at line boundaries
    lines = [
        line.strip()
        for line in text.splitlines()
    ]

    # Remove completely empty lines
    lines = [
        line
        for line in lines
        if line
    ]

    # Normalize repeated spaces and tabs
    cleaned_lines = [
        re.sub(r"[ \t]+", " ", line)
        for line in lines
    ]

    return "\n".join(cleaned_lines)

Understanding the function
Step 1: Split the text into lines

text.splitlines()

Creates a list containing separate lines.

Step 2: Remove unnecessary spaces

line.strip()

Removes leading and trailing whitespace.

Step 3: Remove empty lines

if line

Keeps only lines containing text.

Step 4: Normalize repeated spaces

re.sub(r"[ \t]+", " ", line)

Replaces repeated spaces or tabs with one space.

Step 5: Join the lines

"\n".join(cleaned_lines)

Combines the cleaned lines.

10.3 Before and after cleaning
Before cleaning

   MEDICAL LABORATORY REPORT

Hemoglobin     13.5   g/dL

WBC      7500 cells/uL
After cleaning

MEDICAL LABORATORY REPORT
Hemoglobin 13.5 g/dL
WBC 7500 cells/uL
10.4 What should we avoid removing?
Medical report text contains punctuation that can be meaningful.

For example:

13.5 — decimal point.
250,000 — comma in a numerical value.
mg/dL — slash in a unit.
12-16 — range separator.
HbA1c — mixed letters and numbers.
Avoid aggressive cleaning such as:

# Do not use this as a general medical OCR cleaner
cleaned_text = re.sub(r"[^a-zA-Z0-9 ]", "", text)

This would remove decimal points, commas, slashes and hyphens. It could damage important medical information.

Recommendation: Keep both the raw OCR output and cleaned OCR text. Cleaning should normalize formatting, not change the underlying recognized values.

11. Complete Practical EasyOCR Implementation
Now let's combine the main concepts into one small Streamlit application.

This example includes:

Image uploading.
Image validation.
EasyOCR reader initialization and reuse.
OCR execution using readtext().
Bounding boxes and confidence scores.
Text extraction.
Low-confidence review flags.
Text cleaning.
Displaying the results.
(Illustrative complete example)

11.1 Complete code
Create a demonstration file named ocr_demo.py:


import streamlit as st
import easyocr
import numpy as np
import re

from PIL import Image, UnidentifiedImageError
from io import BytesIO

# -----------------------------------
# 1. Initialize and reuse OCR reader
# -----------------------------------

@st.cache_resource
def load_ocr_reader():

    return easyocr.Reader(
        ["en"],
        gpu=False
    )

# -----------------------------------
# 2. Clean extracted OCR text
# -----------------------------------

def clean_ocr_text(text):

    lines = [
        line.strip()
        for line in text.splitlines()
    ]

    lines = [
        line for line in lines if line
    ]

    cleaned_lines = [
        re.sub(r"[ \t]+", " ", line)
        for line in lines
    ]

    return "\n".join(cleaned_lines)

# -----------------------------------
# 3. Process image using EasyOCR
# -----------------------------------

def extract_text_from_image(image):

    reader = load_ocr_reader()

    image_array = np.array(image)

    results = reader.readtext(
        image_array,
        detail=1,
        paragraph=False
    )

    extracted_lines = []
    detections = []

    for result in results:

        bounding_box = result[0]
        text = result[1]
        confidence = float(result[2])

        extracted_lines.append(text)

        detections.append({
            "Text": text,
            "Confidence": round(confidence, 3),
            "Review Required": confidence < 0.50,
            "Bounding Box": str(bounding_box)
        })

    raw_text = "\n".join(extracted_lines)

    cleaned_text = clean_ocr_text(raw_text)

    return {
        "raw_text": raw_text,
        "cleaned_text": cleaned_text,
        "detections": detections
    }

# -----------------------------------
# 4. Streamlit interface
# -----------------------------------

st.title("Medical Report AI - OCR Demo")

st.write(
    "Upload a supported medical report image "
    "to extract its text."
)

uploaded_file = st.file_uploader(
    "Upload Report Image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    try:

        image = Image.open(
            BytesIO(uploaded_file.getvalue())
        )

        image.load()
        image = image.convert("RGB")

        st.image(
            image,
            caption="Uploaded Medical Report"
        )

    except (UnidentifiedImageError, OSError, ValueError):

        st.error("Unable to read this image.")
        st.stop()

    if st.button("Extract Text"):

        try:

            with st.spinner("Running OCR..."):

                output = extract_text_from_image(image)

            if not output["detections"]:

                st.warning("No text was detected.")

            else:

                st.success("OCR processing completed.")

                st.subheader("Extracted Text")

                st.text_area(
                    "Cleaned OCR Output",
                    output["cleaned_text"],
                    height=250
                )

                st.subheader("OCR Detection Details")

                st.dataframe(
                    output["detections"],
                    use_container_width=True
                )

                low_confidence = [
                    item for item in output["detections"]
                    if item["Review Required"]
                ]

                if low_confidence:

                    st.warning(
                        "Some OCR detections need manual review."
                    )

                    st.dataframe(low_confidence)

                st.subheader("Raw OCR Output")

                st.text(output["raw_text"])

        except Exception:

            st.error(
                "OCR processing failed. "
                "Please check the image and try again."
            )
11.2 How the complete implementation works
Step	Function	Responsibility
1	load_ocr_reader()	Initializes and reuses EasyOCR.
2	clean_ocr_text()	Normalizes extracted text.
3	extract_text_from_image()	Executes OCR and organizes detections.
4	st.file_uploader()	Receives the uploaded image.
5	Image.open()	Reads the image using Pillow.
6	reader.readtext()	Recognizes text from the image.
7	st.dataframe()	Displays OCR detections and confidence.
8	st.text_area()	Displays cleaned extracted text.
To run the demonstration:

streamlit run ocr_demo.py

Scope note: This demonstration accepts image files only. It does not implement PDF page conversion or claim support for every file type supported by your existing project. It also does not implement parameter identification.

11.3 How OCR output moves to the next stage
The OCR function returns a dictionary:

output = {
    "raw_text": raw_text,
    "cleaned_text": cleaned_text,
    "detections": detections
}

The most important output for subsequent text processing is:

cleaned_text = output["cleaned_text"]

For example, it may contain:

MEDICAL LABORATORY REPORT
Hemoglobin 13.5 g/dL
WBC 7500 cells/uL
Platelets 250000 cells/uL
Glucose 160 mg/dL
The next parameter-extraction module can receive this string as input.

The detection list should also be retained because it contains confidence scores and bounding-box information that may help review uncertain OCR results.

OCR module output

(Ready for next processing stage)

raw_text: Original recognized text.

cleaned_text: Normalized text.

detections: Individual text regions, confidence scores and bounding boxes.

review_required: Flags for low-confidence detections.

Next module input

The cleaned OCR text, together with its review information, can be supplied to the parameter-extraction stage.

12. Important Points to Remember
Before considering the EasyOCR implementation complete, remember these engineering principles:

Initialize the OCR reader once and reuse it.
Use readtext() with detailed output when confidence and bounding-box inspection are needed.
Preserve the original OCR output.
Do not silently discard low-confidence detections.
Keep numerical punctuation and measurement units during text cleaning.
Treat OCR confidence as a review signal, not proof of correctness.
Do not classify medical parameters inside the OCR module.
Keep OCR processing separate from parameter extraction.
Handle invalid images and OCR failures appropriately.
Verify extracted values against the original report during testing.
Stage 1 completion
(EasyOCR implementation walkthrough completed)

We have covered all ten requested EasyOCR topics, including an integrated Streamlit example.

We will stop here. The next stage will be parameter extraction: identifying medical parameter names, numerical values, units and reference ranges from the OCR text, including handling variations such as Hb, Hemoglobin and different report layouts.


Context window full
Start a new chat with an automatic summary of this conversation, or upgrade to continue here with more context available in every chat.



