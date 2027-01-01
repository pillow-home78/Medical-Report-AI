Act as a Senior Software Engineer and AI Project Architect.

I want to develop an AI-powered application named "Medical Report AI" as my MCA final-year project.

The main objective is to create a web application that allows users to upload medical reports, extract important medical information, analyze health parameters, and understand their reports through an AI-powered chatbot.

Before starting development, help me establish the complete project requirements.

Discuss the following:

1. Problem identification.
2. Problem statement.
3. Project objectives.
4. Existing problems in manual medical report interpretation.
5. Proposed AI-based solution.
6. Functional requirements.
7. Non-functional requirements.
8. Project scope.
9. Expected outcomes.

The application will eventually include OCR-based report extraction, health parameter analysis, an AI chatbot, report history, report comparison, and PDF report generation.

I want an interactive discussion rather than a generic project description.

Ask me relevant questions, explain your recommendations, and help me make technical decisions.

answer:Absolutely. We'll approach **Medical Report AI** as a professional software engineering project, following the Software Development Life Cycle (SDLC).

I will act as your **Senior Software Engineer and AI Project Architect**\. Instead of giving you a ready-made generic project description, we'll establish the requirements step by step, discuss technical decisions, and finalize each section before moving forward.

One important thing: Since you already have an implementation of Medical Report AI, our requirements should also reflect the actual features and architecture of your application rather than describe an unrealistic system.

# Medical Report AI – Project Planning



# Medical Report AI

AI-powered Medical Report Analysis and Understanding System

**Proposed project category\:** AI-powered Healthcare Web Application

**Development approach\:** Requirement Analysis → System Design → Architecture → Implementation → Testing → Deployment

## Our project planning roadmap

We'll work through these stages\:

1. **Problem Identification**
   
   Identify the actual problem and who experiences it.
2. **Problem Statement**
   
   Convert the identified problem into a clear technical problem statement.
3. **Project Objectives**
   
   Define exactly what the application aims to achieve.
4. **Existing System Analysis**
   
   Understand the limitations of manual medical report interpretation.
5. **Proposed Solution**
   
   Decide how AI, OCR, data analysis and RAG-based chatbot technology will address those problems.
6. **Functional Requirements**
   
   Define what users can actually do with the application.
7. **Non-Functional Requirements**
   
   Define security, performance, reliability, usability and scalability.
8. **Project Scope**
   
   Establish what is included and excluded.
9. **Expected Outcomes**
   
   Define the final deliverables and expected application behaviour.

---

# Stage 1: Problem Identification

Let's first understand the problem before deciding the technology.

### 1\. What problem are we trying to solve?

Medical reports contain different health parameters, numerical values, units and reference ranges.

For example\:

**Sample medical blood report**

Health Parameter Reported Value

---

Illustrative sample only. Actual interpretation depends on laboratory reference ranges and clinical context.

A common difficulty is that users can see their medical values but may not understand\:

- What each health parameter represents.
- Whether a value is within the laboratory's reference range.
- What high or low values might indicate.
- Which parameters need further discussion with a doctor.
- How their current report differs from an older report.

### 2\. My proposed problem identification

I recommend identifying the central problem as\:

**Difficulty in understanding and managing medical reports due to complex medical terminology, numerical health parameters and the absence of an accessible, consolidated report-analysis system.**

This gives our project a clear purpose.

### 3\. Who are the target users?

My initial recommendation is\:

- General individuals who receive medical reports.
- Patients who want to understand their laboratory results.
- Individuals who maintain multiple medical reports.
- Caregivers who help family members manage medical documents.

The application should support understanding and organization, not replace doctors or provide definitive medical diagnoses.

---

# First interactive discussion

Before finalizing the problem identification, I want to establish one important project decision.

**Question 1: Who should be the primary target audience of Medical Report AI?**

**General users and patients**

Anyone who wants to understand their medical reports.

**Patients with regular medical tests**

People who frequently undergo blood tests and other laboratory tests.

**Patients and their caregivers**

People managing their own and family members' reports.

**Healthcare students and general users**

People interested in understanding medical parameters for educational purposes.

Other target audience

[Submit answer]

**My recommendation\:** General users and patients, because it gives the project a broader practical application.

Once we establish this, we'll finalize Problem Identification, move to Problem Statement, and progressively build a proper Software Requirements Specification (SRS).

**No coding yet. First, we'll make sure we know exactly what we are building and why.**

chatgpt:I would prefer General Users and Patients as the primary target audience.

The main purpose of Medical Report AI is to help individuals understand their medical reports without requiring them to interpret complex medical terminology and numerical parameters on their own.

However, I also want the application to be useful for individuals who regularly undergo medical tests and maintain multiple reports over time.

One additional requirement is that the system should not simply analyze a single report. It should also help users review previous reports, compare health parameters, and interact with an AI chatbot to understand medical terminology and report-related information.

Please consider these requirements while finalizing the problem identification.

Let's proceed with the Problem Statement, keeping the actual functionality and intended purpose of the application in mind.

answer:Excellent. This gives Medical Report AI a much clearer purpose. We are not building just a medical report reader; we are building a system that helps users **understand, analyze, maintain, and compare their medical reports over time.**

Let's finalize the first stage and move to the Problem Statement.

# Stage 1: Finalized Problem Identification

## 1.1 Identified Problem

Medical reports contain important health information in the form of medical terminology, numerical parameters, units, and laboratory reference ranges. However, general users and patients often find it difficult to understand these reports without medical knowledge.

The problem becomes more significant for individuals who undergo medical tests regularly and maintain multiple reports. They may find it difficult to track changes in health parameters, compare previous and current results, and understand the significance of those changes.

Additionally, existing manual methods do not provide an integrated platform where users can extract information from medical reports, analyze health parameters, maintain report history, compare reports, and ask questions about their medical information.

## 1.2 Key Problems Identified

| No. | Identified problem |
|--------|--------|
| 1 | Difficulty understanding complex medical terminology. |
| 2 | Difficulty identifying normal, high and low health parameters. |
| 3 | Manual reading and interpretation of medical reports. |
| 4 | Difficulty maintaining and organizing multiple reports. |
| 5 | No convenient way to compare previous and current reports. |
| 6 | Difficulty understanding changes in health parameters over time. |
| 7 | Lack of an interactive system for report-related queries. |

## 1.3 Final Problem Identification

**Medical Report AI aims to address the difficulty faced by general users and patients in understanding and managing their medical reports by providing an integrated AI-powered platform for medical information extraction, health parameter analysis, report management, historical comparison, and interactive medical information assistance.**

(Stage 1 completed)

---

# Stage 2: Problem Statement

A problem statement should explain three things\:

1. What problem exists?
2. Why does the problem need to be addressed?
3. What kind of solution is required?

## 2.1 Proposed Problem Statement

**Problem Statement – Medical Report AI**

General users and patients often face difficulties understanding their medical reports due to complex medical terminology, numerical health parameters, and laboratory reference ranges. Manually interpreting these reports requires time and a certain level of medical knowledge.

Furthermore, individuals who undergo regular medical tests often struggle to organize multiple medical reports, track changes in health parameters, and compare their previous and current results.

There is a need for an integrated, user-friendly system that can automatically extract relevant information from medical reports, analyze health parameters, maintain report history, compare multiple reports, and provide understandable explanations through an AI-powered chatbot.

Therefore, the proposed project, **Medical Report AI**, aims to develop an AI-powered web application that simplifies medical report understanding and management using Optical Character Recognition (OCR), automated health parameter analysis, AI-based conversational assistance, and historical report comparison.

## 2.2 Why this problem statement is appropriate

It covers the actual functionality of your application\:

| Application functionality | Problem addressed |
|--------|--------|
| OCR-based extraction | Manual reading and data entry |
| Health parameter analysis | Difficulty interpreting numerical values |
| AI chatbot | Difficulty understanding medical terminology |
| Report history | Difficulty organizing multiple reports |
| Report comparison | Difficulty tracking changes over time |
| PDF generation | Difficulty maintaining or sharing organized analysis summaries |

One important architectural recommendation: the chatbot should explain extracted report information and answer general medical-information questions, while clearly distinguishing educational explanations from clinical diagnosis.

---

# Stage 2 – One important technical decision

Before we finalize the Problem Statement, I want to clarify the type of medical reports your system should support.

This decision will influence the OCR engine, extraction logic, parameter analysis, and overall project scope.

**Question 2: Which types of medical reports should Medical Report AI support?**

**Blood test reports only**

CBC, Hemoglobin, Glucose, Cholesterol, Liver and Kidney function tests, etc.

**Multiple laboratory report types**

Blood tests, urine tests, thyroid tests, lipid profiles, etc.

**Almost all types of medical reports**

Laboratory reports, diagnostic reports and other medical documents.

**Start with blood reports, expand later**

Initially support blood and laboratory reports, with future expansion.

[Confirm decision]

**My recommendation: Start with blood and laboratory reports, with the possibility of supporting additional report types in future versions.**

This provides a realistic and technically manageable scope for an MCA final-year project while still allowing meaningful AI, OCR, RAG and data-analysis capabilities.

After this decision, we'll move to **Stage 3: Project Objectives**, where we'll define measurable objectives rather than simply listing features.

chatgpt:I would prefer to start with blood and laboratory reports, with the possibility of expanding support to additional medical report types in future versions.

The initial scope should focus on commonly used blood test parameters, including CBC, glucose, lipid profile, and other relevant laboratory values.

I also want the application to handle different report formats where possible, since laboratory reports may vary in layout, terminology, units, and reference ranges.

The system should extract available information and analyze parameters based on the reference ranges provided in the reports rather than assuming fixed values for every laboratory.

Please finalize the Problem Statement based on this scope and proceed to Stage 3: Project Objectives.

While defining the objectives, keep the actual capabilities of Medical Report AI in mind, including OCR extraction, parameter analysis, RAG-based chatbot, report history, report comparison, and PDF generation.

answer:Excellent. This is an important technical decision because laboratory reports do not follow one universal format. Different laboratories may use different layouts, parameter names, measurement units, and reference ranges.

Therefore, Medical Report AI should be designed around **flexible medical information extraction and report-specific reference range analysis**, rather than relying entirely on predefined fixed values.

Let's finalize Stage 2 and establish measurable objectives for Stage 3.

# Stage 2: Final Problem Statement

(Finalized)

## 2.1 Problem Statement

**Medical Report AI – Problem Statement**

General users and patients often face difficulties understanding their medical reports due to complex medical terminology, numerical health parameters, varying measurement units, and laboratory-specific reference ranges. Manually interpreting these reports requires time and a certain level of medical knowledge.

The problem becomes more challenging for individuals who regularly undergo medical tests and maintain multiple reports, as they may struggle to organize their medical records, track changes in health parameters, and compare previous and current laboratory results.

Additionally, medical reports may differ in document formats, layouts, parameter naming conventions, units, and reference ranges, making automated information extraction and analysis challenging.

There is a need for an integrated, user-friendly system that can extract relevant information from different blood and laboratory report formats, analyze health parameters using the reference ranges available in the respective reports, maintain report history, compare historical results, and provide understandable explanations through an AI-powered conversational interface.

Therefore, the proposed project, **Medical Report AI**, aims to develop an AI-powered web application that simplifies medical report understanding and management using OCR-based information extraction, automated health parameter analysis, Retrieval-Augmented Generation (RAG)-based conversational assistance, historical report management, report comparison, and PDF report generation.

## 2.2 Technical considerations established

| Area | Agreed requirement |
|--------|--------|
| Initial report coverage | Blood and laboratory reports |
| Main parameters | CBC, glucose, lipid profile and other relevant laboratory values |
| Document formats | Different report layouts and formats where technically supported |
| Parameter extraction | Extract available values, units and reference ranges |
| Analysis | Prefer the reference range provided in the uploaded report |
| Missing information | Do not invent missing values or reference ranges |
| Historical records | Maintain multiple reports |
| Comparison | Compare corresponding parameters across reports |
| AI assistance | RAG-based chatbot |
| Future expansion | Additional medical report categories |

**Important engineering rule\:** If a reference range is missing, unclear, or cannot be confidently extracted, the system should mark the parameter as undetermined rather than silently applying an assumed range. Unit differences must also be handled before comparing values.

This is particularly important for the reliability of your project.

---

# Stage 3: Project Objectives

## 3.1 What are project objectives?

Project objectives describe what we intend to achieve by developing the application.

They are different from functional requirements\:

- **Objectives\:** What the project aims to accomplish.
- **Functional requirements\:** What specific operations the application must perform to accomplish those objectives.

For Medical Report AI, I recommend defining one primary objective supported by eight specific objectives.

## 3.2 Primary Objective

**To develop an AI-powered web application that simplifies the understanding and management of medical reports by automatically extracting medical information, analyzing health parameters, providing conversational assistance, and enabling users to maintain and compare their medical records over time.**

## 3.3 Specific Objectives

**Objective 1 – Automated Medical Report Extraction**

To implement an OCR-based system that extracts relevant medical information, including parameter names, numerical values, units, and available reference ranges from uploaded blood and laboratory reports.

**Objective 2 – Health Parameter Analysis**

To analyze extracted health parameters by comparing their values with the corresponding reference ranges provided in the uploaded reports and classifying them as Normal, High, Low, or Undetermined, wherever applicable.

**Objective 3 – Simplified Medical Information**

To present extracted medical information in a structured and understandable format so that general users can better understand their laboratory results and associated medical terminology.

**Objective 4 – AI-Powered Conversational Assistance**

To integrate a Retrieval-Augmented Generation (RAG)-based chatbot that enables users to ask questions about medical terminology, health parameters, and their uploaded report information.

**Objective 5 – Medical Report History Management**

To provide a report history feature that allows users to maintain and access their previously uploaded and analyzed medical reports.

**Objective 6 – Historical Report Comparison**

To enable users to compare multiple medical reports and observe changes in corresponding health parameters over time.

**Objective 7 – PDF Report Generation**

To generate downloadable PDF summaries containing extracted medical information, parameter analysis, and relevant report insights.

**Objective 8 – Extensible Application Architecture**

To develop a modular and maintainable application architecture that supports future improvements, additional laboratory report formats, and expansion to other medical report categories.

---

## 3.4 Mapping objectives to application features

This mapping will help us later when preparing the SRS, system architecture, project synopsis, and final-year documentation.

| Objective | Corresponding feature |
|--------|--------|
| 1 | OCR Service |
| 2 | Health Parameter Analysis |
| 3 | Structured Analysis Dashboard |
| 4 | RAG-based AI Chatbot |
| 5 | Report History |
| 6 | Report Comparison |
| 7 | PDF Generator |
| 8 | Modular Application Architecture |

## 3.5 Expected technical workflow

**Upload Medical Report**

PDF / Image

**OCR-Based Text Extraction**

Extract values, units and reference ranges

**Health Parameter Analysis**

Compare values against report-specific ranges

**Analysis Dashboard**

Understand results

**Report History**

Store and retrieve reports

**RAG Chatbot**

Ask questions

**Report Comparison**

Track changes

**PDF Report Generation**

Download analysis summary

## 3.6 Recommended success criteria

For a professionally structured project, objectives should eventually be measurable. I recommend these initial success criteria\:

- Successfully extract supported medical information from sample PDF and image reports.
- Correctly identify available parameter values, units and reference ranges.
- Avoid generating classifications when required information is unavailable or unreliable.
- Allow users to access previously analyzed reports.
- Display meaningful comparisons between compatible parameters.
- Provide relevant answers to report-related chatbot questions.
- Generate downloadable PDF analysis summaries.

These are proposed evaluation criteria, not claims that every document format will be supported perfectly.

(Stage 3 – Project Objectives completed)

---

# Next: Stage 4 – Existing System Analysis

Now we'll examine how people currently understand and manage medical reports without an integrated AI-powered application.

We'll identify\:

1. Manual interpretation of laboratory reports.
2. Manual tracking of medical records.
3. Manual comparison of previous reports.
4. Limitations of existing digital report-viewing systems.
5. The gap that Medical Report AI intends to address.

**One important question before Stage 4\:** Should we consider existing hospital/laboratory portals and basic PDF report viewers as part of the existing system analysis, alongside traditional manual interpretation?

My recommendation is yes. This will make your project's justification stronger and more academically convincing.

**chatgpt**: Yes, I agree. We should include traditional manual interpretation, hospital and laboratory portals, and basic PDF report viewers in the existing system analysis.

However, I want the comparison to be technically realistic.

Please distinguish between:

1. Traditional manual medical report interpretation.
2. Basic digital medical report viewing and storage systems.
3. Hospital and laboratory portals that provide access to test results.
4. Integrated AI-assisted systems that offer report extraction, parameter analysis, conversational assistance, and historical comparison.

Identify the limitations and functionality gaps without making unsupported claims about existing healthcare platforms.

I want Medical Report AI's contribution to be clearly explained, particularly its combination of OCR-based extraction, report-specific parameter analysis, RAG-based chatbot assistance, report history, report comparison, and PDF generation.

Also, please maintain consistency with the actual application. Its existing classification statuses are Normal, High, Low, and Unknown. Do not introduce a different classification system unless there is a technical justification.

Let's complete Stage 4 and then proceed to the Proposed System.

**answer**: Agreed. We'll make Stage 4 a balanced comparison rather than claiming that existing healthcare systems are incapable of performing these functions.

A hospital portal, for example, may already provide digital reports, historical records, graphs, and other useful features. Our project should not dismiss those capabilities. Instead, we'll identify the specific combination of functionalities that Medical Report AI aims to bring together.

We'll also retain your application's actual classification statuses\:

- **Normal**
- **High**
- **Low**
- **Unknown**

We will not introduce an additional status such as Critical or Abnormal.

# Stage 4: Existing System Analysis

## 4.1 Introduction

Medical reports are traditionally accessed and understood through manual interpretation, digital document viewers, hospital information systems, and laboratory portals.

These approaches help users access their medical information, but the level of automation, analysis, conversational assistance, and historical comparison varies depending on the system.

For this project, existing approaches are divided into four categories.

## 4.2 Category 1: Traditional Manual Medical Report Interpretation



**Description**

Users receive printed laboratory reports and manually examine parameter names, numerical values, units, and reference ranges. They may consult a doctor or search for explanations when they do not understand particular results.

**Typical functionality**

- Reading printed medical reports.
- Manually identifying health parameters.
- Checking values against laboratory reference ranges.
- Consulting healthcare professionals for interpretation.
- Maintaining physical copies of previous reports.

**Limitations**

1. Understanding medical terminology may require medical knowledge.
2. Manually locating individual parameters can be time-consuming.
3. Maintaining multiple physical reports can be inconvenient.
4. Comparing historical values requires manual examination.
5. Users may misinterpret numerical values or ignore differences in measurement units.

## 4.3 Category 2: Basic Digital Medical Report Viewing and Storage Systems



**Description**

These systems allow users to view, download, and store medical reports digitally, generally as PDF documents or image files.

**Typical functionality**

- Viewing PDF medical reports.
- Downloading and saving documents.
- Searching or scrolling through report content.
- Organizing files into folders.
- Sharing digital documents.

**Limitations**

1. Basic viewers primarily display document content rather than automatically interpreting it.
2. Users may still need to identify and understand individual parameters manually.
3. Extracted values may not be available in a structured format.
4. Comparing corresponding parameters across multiple reports may require manual work.
5. Conversational assistance is not inherently available in a basic document viewer.

*Note\:* Advanced document-management systems may offer OCR, search, and additional analysis. These limitations describe basic viewers, not every digital document platform.

## 4.4 Category 3: Hospital and Laboratory Portals



**Description**

Hospital and diagnostic laboratory portals provide patients with online access to their medical records and laboratory test results.

**Typical functionality**

Depending on the provider, these platforms may offer\:

- Online access to laboratory test results.
- Downloadable reports.
- Previous test records.
- Patient-specific medical information.
- Notifications when reports become available.
- Graphs or historical trends for certain parameters.

**Potential limitations and gaps**

1. Features and capabilities differ between healthcare providers.
2. Records may be distributed across different hospital or laboratory platforms.
3. Users may need to access separate portals to retrieve reports from different providers.
4. Explanations of medical terminology and parameter-specific questions may vary by platform.
5. Comparing reports from different providers may be difficult when their formats, units, and parameter names differ.

Importantly, we should not claim that all hospital portals lack AI, historical comparison, or automated analysis. Some advanced platforms already provide such functionality.

## 4.5 Category 4: Integrated AI-Assisted Medical Report Systems



**Description**

AI-assisted healthcare applications can combine document processing, automated information extraction, health data analysis, and conversational interfaces.

**Potential functionality**

- OCR-based extraction of medical information.
- Automated identification of health parameters.
- AI-assisted explanations.
- Chatbot-based interaction.
- Historical data visualization.
- Comparison of medical results.

**Challenges and limitations to consider**

1. OCR accuracy may vary with image quality and document layout.
2. Parameter names and units may differ across laboratories.
3. Incorrectly extracted reference ranges can lead to misleading classifications.
4. AI-generated explanations require appropriate validation and safeguards.
5. Historical comparisons require compatible parameters, units, and meaningful reference context.
6. Data privacy and protection are important when handling medical information.

These are engineering challenges, not universal shortcomings of all AI-assisted systems.

---

## 4.6 Comparative Analysis of Existing Approaches

The following table summarizes the differences between these approaches.

| Capability | Manual | Basic viewer | Hospital portal | Medical Report AI |
|--------|--------|--------|--------|--------|
| View medical reports | Yes | Yes | Yes | Yes |
| OCR extraction | Manual | Not inherent | Varies | Yes |
| Structured parameter analysis | Manual | Not inherent | Varies | Yes |
| Report-specific reference ranges | Manual checking | Document display | Varies | Yes, where reliably extracted |
| AI chatbot | No | Not inherent | Varies | Yes |
| Report history | Physical records | File-based | Provider-dependent | Yes |
| Report comparison | Manual | Manual | Varies | Yes |
| PDF analysis summary | Manual preparation | Not inherent | Varies | Yes |

*Here, "Not inherent" means the capability is not a standard function of that category. It does not mean that advanced products cannot provide it.*

## 4.7 Identified Research and Functional Gap

Based on the comparison, the main opportunity for Medical Report AI is to provide an integrated workflow that combines multiple capabilities within one application.

The specific gaps we aim to address are\:

1. **Automated extraction\:** Converting medical report documents into structured information using OCR.
2. **Context-aware analysis\:** Evaluating extracted values against the reference ranges available in the respective reports.
3. **Accessible explanations\:** Helping users understand medical terminology through a RAG-based chatbot.
4. **Centralized report management\:** Maintaining multiple medical reports in one application.
5. **Historical comparison\:** Comparing corresponding parameters across different reports.
6. **Downloadable summaries\:** Generating PDF documents containing report analysis.

### 4.8 Contribution of Medical Report AI

## What Medical Report AI brings together

**OCR Extraction**

Extract medical information from uploaded reports.

**Parameter Analysis**

Classify values using available report-specific ranges.

**RAG Chatbot**

Answer questions using retrieved information and AI assistance.

**Report History**

Maintain previously uploaded reports.

**Report Comparison**

Review changes in health parameters over time.

**PDF Generation**

Create downloadable analysis summaries.

**The main contribution\:** Medical Report AI combines document extraction, report-specific health parameter analysis, conversational assistance, historical report management, comparison, and PDF generation in a single user-oriented application.

This is a functional integration contribution. We should not claim that each individual feature is entirely new to the healthcare industry.

(Stage 4 completed)

---

# Stage 5: Proposed System

Now we move from identifying existing problems to explaining how our application addresses them.

## 5.1 Introduction to the Proposed System

Medical Report AI is an AI-powered web application designed to simplify the understanding and management of blood and laboratory medical reports.

The system allows users to upload medical reports in supported document formats. It uses Optical Character Recognition (OCR) to extract relevant information, including health parameter names, measured values, units, and available reference ranges.

The extracted information is processed by the health parameter analysis module, which evaluates values against their corresponding reference ranges and assigns one of the application's four existing statuses\:

(Normal) (High) (Low) (Unknown)

The application also provides an AI-powered chatbot using Retrieval-Augmented Generation (RAG), allowing users to ask questions about medical terminology and report-related information.

Additionally, users can access their previous reports, compare health parameters across multiple reports, and generate downloadable PDF analysis summaries.

## 5.2 Major Components of the Proposed System

### 1\. Medical Report Upload and OCR Extraction


- Accept supported medical report files.
- Extract text using OCR.
- Identify parameter names and corresponding values.
- Extract available units and reference ranges.
- Process different laboratory report layouts where possible.

**Technical consideration\:** OCR extracts text; it does not automatically guarantee correct identification of every parameter. Extraction and validation must be separate steps.

### 2\. Health Parameter Analysis


- Process extracted parameter values.
- Identify available reference ranges.
- Compare measured values with their corresponding ranges.
- Assign Normal, High, Low, or Unknown.
- Display understandable analysis and insights.

An important rule is that the system must not assume a universal reference range when the report does not provide a usable range.

### 3\. RAG-Based AI Chatbot


The chatbot will help users understand\:

- Medical terminology.
- Functions of different health parameters.
- General explanations of laboratory results.
- Questions related to uploaded reports.
- Relevant health information retrieved from the knowledge base.

The RAG architecture combines information retrieval with a language model to generate contextual responses.

It should distinguish between information found in the uploaded report, general educational knowledge, and information that cannot be established from available data.

### 4\. Report History Management


- Maintain previously uploaded reports.
- Display report records.
- Allow users to revisit historical analysis.
- Organize multiple reports for easier access.

### 5\. Report Comparison


- Select two or more historical reports.
- Identify corresponding health parameters.
- Compare their measured values.
- Display changes over time.
- Handle incompatible units and missing values carefully.

A numerical difference should not automatically be interpreted as an improvement or deterioration in health.

### 6\. PDF Report Generation


- Generate a downloadable PDF summary.
- Include extracted medical information.
- Include parameter classifications.
- Include relevant analysis and insights.
- Present information in a structured format.

---

## 5.3 Overall System Workflow

The proposed application will follow this workflow\:

**User uploads medical report**

Supported PDF or image document

**OCR Processing**

Text extraction and preprocessing

**Information Extraction and Validation**

Parameter names, values, units and reference ranges

**Health Parameter Analysis**

Normal / High / Low / Unknown

**Application Features**

Analysis Dashboard

RAG Chatbot

Report History

Report Comparison

**PDF Report Generation**

Downloadable report summary

## 5.4 Technical Architecture Alignment

Since Medical Report AI already has an implementation, we should align the proposed system with its actual technologies rather than introduce unnecessary new technologies.

| Component | Technology |
|--------|--------|
| Frontend and web application | Python, Streamlit |
| OCR | EasyOCR |
| Data processing | Python |
| AI chatbot | RAG architecture |
| Language model | Ollama – Qwen2.5:3B |
| Vector database | FAISS |
| Embeddings | Sentence Transformers |
| PDF generation | ReportLab |
| Version control | Git and GitHub |

These technologies form the implementation foundation of your existing application.

## 5.5 Expected Advantages of the Proposed System

1. Simplifies understanding of medical laboratory reports.
2. Reduces the need for manual extraction of medical information.
3. Provides structured health parameter analysis.
4. Supports multiple laboratory report formats where extraction is reliable.
5. Helps users maintain their medical reports in one place.
6. Makes historical report comparison easier.
7. Provides interactive AI-based educational assistance.
8. Generates downloadable analysis summaries.
9. Provides a foundation for future expansion.

## 5.6 Limitations and Safety Considerations

A professional healthcare-related project should explicitly acknowledge its limitations.

- The application is not a medical diagnostic system.
- OCR accuracy depends on document quality and layout.
- Not every medical report format or parameter is guaranteed to be supported.
- Reference ranges may differ between laboratories and individuals.
- Missing or unreliable information must be marked Unknown.
- AI chatbot responses may contain inaccuracies and should not replace professional medical advice.
- Medical reports contain sensitive information and must be handled securely.

---

# Stage 5: Finalized Proposed System

(Proposed System established)

Our proposed system is an integrated AI-powered medical report understanding and management application combining OCR-based extraction, report-specific health parameter analysis, RAG-based conversational assistance, historical report management, report comparison, and PDF generation.

The initial implementation focuses on blood and laboratory reports, with provision for future expansion.

---

# What comes next?

We have now completed\:

Problem Identification (Completed)

---

Problem Statement (Completed)

---

Project Objectives (Completed)

---

Existing System Analysis (Completed)

---

Proposed System (Completed)

---

**Next: Stage 6 – Functional Requirements**

(Upcoming)

## One important question before Stage 6

How should we define the users of Medical Report AI?

**My recommendation\:** Initially, define one primary user role: General User/Patient. Users can upload reports, view analysis, access history, compare reports, interact with the chatbot, and generate PDFs.

We can consider administrator accounts, doctor accounts, authentication, and multi-user data isolation separately as architectural decisions.

This keeps the initial project scope realistic and aligned with your existing application.

Would you prefer to keep the initial system focused on a single user role, or include separate patient and administrator roles from the beginning?
Do not start writing code yet. First help me establish a clear and professionally structured project plan.

**chatgpt**:I would prefer to keep the initial version focused on a single primary user role: General User/Patient.



The main purpose is to allow individuals to upload and analyze their medical reports independently.



The user should be able to:

1. Upload supported medical reports.
2. View OCR-extracted information.
3. Access health parameter analysis.
4. Interact with the AI-powered chatbot.
5. Access previously processed reports through report history.
6. Compare multiple reports.
7. Generate and download PDF analysis summaries.

I do not want to introduce separate administrator or doctor dashboards because they are not part of the current implementation.



However, please distinguish between the application's existing functionality and optional features such as authentication or multi-user data isolation.



Now proceed with Stage 6: Functional Requirements.



Prepare a structured and detailed Functional Requirements Specification (FRS).



For every requirement, include:

- Requirement ID.
- Requirement description.
- Expected system behaviour.
- Input.
- Output.
- Relevant application module.

Please ensure that all requirements are consistent with the actual Medical Report AI implementation. Do not introduce features that have not been implemented as existing functionality.

**answer:** Perfect. We'll keep the initial version focused on a **single General User/Patient role**, without introducing separate doctor or administrator dashboards.

There is another important distinction we'll maintain throughout this FRS\:

- **Implemented functionality\:** Features already present in the Medical Report AI application.
- **Optional enhancements\:** Features that may be introduced in future versions but are not considered existing functionality.
- **Technical limitations\:** Things the application may not reliably support in every situation.

I will use the existing project modules and implementation as the baseline rather than designing an entirely new application.

# Stage 6: Functional Requirements Specification (FRS)

# Medical Report AI

**Functional Requirements Specification**

| Document detail | Description |
|--------|--------|
| Project | Medical Report AI |
| Document | FRS |
| Version | 1.0 |
| Primary user | General User / Patient |
| Application type | AI-powered web application |
| Initial coverage | Blood and laboratory reports |

## 6.1 Introduction

The Functional Requirements Specification defines the operations and functionalities that Medical Report AI is designed to provide.

It describes how users interact with the application, how the system processes uploaded medical reports, and what outputs are generated by different application modules.

The application primarily focuses on\:

1. Medical report uploading.
2. OCR-based information extraction.
3. Health parameter analysis.
4. AI-powered chatbot assistance.
5. Medical report history.
6. Medical report comparison.
7. PDF report generation.

## 6.2 User Role

The initial application has one primary user role.

| User role | Responsibilities |
|--------|--------|
| General User / Patient | Upload, analyze, view, compare and manage medical reports and interact with the AI chatbot. |

No separate doctor or administrator dashboard is included in the current project scope.

## 6.3 Functional Requirements Classification

We will organize the requirements into seven modules.

(FR-01) **Medical Report Upload**

(FR-02) **OCR Information Extraction**

(FR-03) **Health Parameter Analysis**

(FR-04) **AI Chatbot Assistance**

(FR-05) **Report History Management**

(FR-06) **Report Comparison**

(FR-07) **PDF Report Generation**

---

# 6.4 Detailed Functional Requirements

## Module 1: Medical Report Upload

**Purpose\:** Allow users to upload medical reports for processing and analysis.

| Field | Specification |
|--------|--------|
| Requirement ID | FR-01 |
| Requirement description | The system shall allow users to upload supported medical report documents. |
| Expected system behaviour | The application accepts a supported file, makes it available for OCR processing, and initiates the report-analysis workflow. |
| Input | Medical report PDF or image file. |
| Output | Uploaded document made available for processing, or an appropriate upload error. |
| Relevant module | `frontend/app.py`, `frontend/ocr_service.py` |

**Detailed requirements**

- FR-01.1: The system shall provide a report-upload interface.
- FR-01.2: The system shall accept supported medical report file formats.
- FR-01.3: The system shall pass the uploaded document to the OCR processing module.
- FR-01.4: The system shall provide appropriate feedback when a document cannot be processed.

## Module 2: OCR-Based Information Extraction

**Purpose\:** Extract relevant medical information from uploaded laboratory reports.

| Field | Specification |
|--------|--------|
| Requirement ID | FR-02 |
| Requirement description | The system shall extract relevant text and medical information from uploaded reports using OCR. |
| Expected system behaviour | The OCR module processes the document and makes extracted text available for identifying medical parameters and associated information. |
| Input | Uploaded medical report document. |
| Output | Extracted report text and available medical information. |
| Relevant module | `frontend/ocr_service.py` |

**Detailed requirements**

- FR-02.1: The system shall perform OCR processing on supported uploaded documents.
- FR-02.2: The system shall extract available medical parameter names.
- FR-02.3: The system shall identify corresponding numerical values wherever extraction is successful.
- FR-02.4: The system shall extract associated measurement units wherever available.
- FR-02.5: The system shall identify laboratory reference ranges wherever available.
- FR-02.6: The system shall process varying report layouts where supported by the extraction logic.
- FR-02.7: The system shall avoid treating unavailable or incorrectly extracted information as verified data.

**Example output**

| Parameter | Extracted value | Unit | Reference range |
|--------|--------|--------|--------|
| Hemoglobin | 10.2 | g/dL | 12–16 |
| WBC | 7,500 | /µL | 4,000–11,000 |
| Platelets | 250,000 | /µL | 150,000–450,000 |

Illustrative example only; actual values and ranges must come from the uploaded report.

## Module 3: Health Parameter Analysis

**Purpose\:** Evaluate extracted health parameters using their corresponding reference ranges.

| Field | Specification |
|--------|--------|
| Requirement ID | FR-03 |
| Requirement description | The system shall analyze extracted health parameters and classify their status. |
| Expected system behaviour | The system compares an extracted numerical value with its corresponding usable reference range and assigns the appropriate classification. |
| Input | Extracted parameter name, numerical value, measurement unit and available reference range. |
| Output | Analyzed parameter information with Normal, High, Low or Unknown status. |
| Relevant module | `frontend/app.py`, `frontend/health_recommendations.py`, `ai-service/ml/predict.py` |

**Detailed requirements**

- FR-03.1: The system shall identify available health parameters from extracted information.
- FR-03.2: The system shall compare parameter values with their corresponding reference ranges.
- FR-03.3: The system shall classify values as Normal when they fall within the applicable reference range.
- FR-03.4: The system shall classify values as High when they exceed the applicable upper reference limit.
- FR-03.5: The system shall classify values as Low when they fall below the applicable lower reference limit.
- FR-03.6: The system shall assign Unknown when the required information is missing, unclear, or insufficient for reliable classification.
- FR-03.7: The system shall display parameter classifications in an understandable format.
- FR-03.8: The system shall provide relevant explanatory information where supported by the analysis module.

**Actual classification system**

**Normal** (Normal)

Value falls within the applicable reference range.

---

**High** (High)

Value exceeds the applicable upper reference limit.

---

**Low** (Low)

Value falls below the applicable lower reference limit.

---

**Unknown** (Unknown)

Required information is unavailable or insufficient for reliable classification.

**Important technical distinction\:** The rule-based reference-range analysis and any experimental ML-based prediction are separate operations. An ML prediction must not silently override the report-specific classification.

---

## Module 4: AI-Powered Chatbot Assistance

**Purpose\:** Help users understand medical terminology, health parameters and information related to their uploaded reports.

| Field | Specification |
|--------|--------|
| Requirement ID | FR-04 |
| Requirement description | The system shall provide an AI-powered conversational interface using Retrieval-Augmented Generation (RAG). |
| Expected system behaviour | The chatbot receives user questions, retrieves relevant information from its knowledge base and generates a contextual response using the integrated language model. |
| Input | User's natural-language question and relevant retrieved context. |
| Output | AI-generated conversational response. |
| Relevant module | `ai-service/rag/connect_memory_with_llm.py`, `frontend/app.py` |

**Detailed requirements**

- FR-04.1: The system shall provide a chatbot interface for submitting questions.
- FR-04.2: The chatbot shall accept questions related to medical terminology and health parameters.
- FR-04.3: The system shall retrieve relevant information from its knowledge base.
- FR-04.4: The system shall generate responses using the integrated language model.
- FR-04.5: The chatbot shall provide understandable explanations of relevant medical concepts.
- FR-04.6: The chatbot shall support questions related to report information where relevant report context is available.
- FR-04.7: The chatbot shall display generated responses to users.
- FR-04.8: The chatbot shall avoid presenting its responses as definitive medical diagnoses.

**Technical implementation**

| Component | Technology |
|--------|--------|
| Retrieval architecture | RAG |
| Language model | Qwen2.5:3B |
| Model execution | Ollama |
| Vector database | FAISS |
| Embedding model | all-MiniLM-L6-v2 |

The chatbot also has English and Roman Hinglish language-handling logic.

## Module 5: Medical Report History Management

**Purpose\:** Allow users to access their previously processed medical reports.

| Field | Specification |
|--------|--------|
| Requirement ID | FR-05 |
| Requirement description | The system shall maintain and provide access to previously processed medical reports through the report history feature. |
| Expected system behaviour | The application records available report-history information and displays previously processed reports for retrieval. |
| Input | Previously uploaded and processed report information. |
| Output | Historical report records and associated available analysis information. |
| Relevant module | `frontend/history.py`, `frontend/report_history/`, `frontend/app.py` |

**Detailed requirements**

- FR-05.1: The system shall maintain records of processed medical reports.
- FR-05.2: The system shall display available historical report records.
- FR-05.3: The system shall allow users to select a previously processed report.
- FR-05.4: The system shall provide access to available information associated with the selected historical report.
- FR-05.5: The system shall retain relevant extracted information and analysis data where supported by the history implementation.

**Expected example**

| Report | Date | Available information |
|--------|--------|--------|
| Report 1 | 10 Dec 2026 | Extracted parameters and analysis |
| Report 2 | 20 Dec 2026 | Extracted parameters and analysis |
| Report 3 | 30 Dec 2026 | Extracted parameters and analysis |

Illustrative history records, not actual patient records.

## Module 6: Medical Report Comparison

**Purpose\:** Enable users to compare health parameters across multiple medical reports.

| Field | Specification |
|--------|--------|
| Requirement ID | FR-06 |
| Requirement description | The system shall allow users to compare available health parameter values from multiple processed medical reports. |
| Expected system behaviour | The comparison module retrieves relevant report information, identifies corresponding parameters and presents their values for comparison. |
| Input | Two or more selected historical reports and their available parameter data. |
| Output | Comparative representation of corresponding health parameter values and changes. |
| Relevant module | `frontend/report_comparison.py`, `frontend/app.py` |

**Detailed requirements**

- FR-06.1: The system shall provide access to previously processed reports for comparison.
- FR-06.2: The system shall allow users to select multiple reports for comparison.
- FR-06.3: The system shall identify corresponding health parameters across selected reports.
- FR-06.4: The system shall display available values of corresponding parameters.
- FR-06.5: The system shall present changes in parameter values across reports.
- FR-06.6: The system shall handle missing or unavailable parameter values appropriately.
- FR-06.7: The system shall avoid misleading comparisons when units or parameter definitions are incompatible.

**Illustrative comparison**

| Parameter | Previous report | Current report |
|--------|--------|--------|
| Hemoglobin | 11.0 g/dL | 10.2 g/dL |
| Glucose | 120 mg/dL | 160 mg/dL |
| WBC | 7,000 /µL | 7,500 /µL |

Illustrative data only. A numerical change alone does not establish a clinical improvement or deterioration.

## Module 7: PDF Report Generation

**Purpose\:** Generate downloadable PDF summaries containing medical report analysis information.

| Field | Specification |
|--------|--------|
| Requirement ID | FR-07 |
| Requirement description | The system shall generate PDF documents containing available medical report analysis information. |
| Expected system behaviour | The PDF generation module receives relevant report and analysis data, formats the information into a document and makes the generated PDF available to the user. |
| Input | Available extracted medical information and parameter analysis. |
| Output | Downloadable PDF analysis summary. |
| Relevant module | `frontend/pdf_generator.py`, `frontend/app.py` |

**Detailed requirements**

- FR-07.1: The system shall provide a PDF generation facility.
- FR-07.2: The system shall include available extracted medical parameters.
- FR-07.3: The system shall include corresponding parameter values and classifications.
- FR-07.4: The system shall include relevant analysis information where available.
- FR-07.5: The system shall format the information into a readable PDF document.
- FR-07.6: The system shall provide a facility to download the generated PDF.

---

# 6.5 Consolidated Functional Requirements Summary

The following table provides a quick reference for the complete FRS.

| ID | Functional requirement | Application module |
|--------|--------|--------|
| FR-01 | Medical report upload | app.py / ocr\_service.py |
| FR-02 | OCR information extraction | ocr\_service.py |
| FR-03 | Health parameter analysis | app.py / health\_recommendations.py |
| FR-04 | RAG-based chatbot | connect\_memory\_with\_llm.py |
| FR-05 | Report history | history.py / report\_history |
| FR-06 | Report comparison | report\_comparison.py |
| FR-07 | PDF generation | pdf\_generator.py |

# 6.6 Existing Functionality vs Optional Future Enhancements

This distinction is particularly important because your final-year documentation must describe the actual application honestly.

(Existing project functionality)

| Feature | Current implementation status |
|--------|--------|
| Medical report upload | Implemented |
| OCR-based extraction | Implemented |
| Health parameter analysis | Implemented |
| Normal / High / Low / Unknown classification | Implemented |
| AI chatbot using RAG | Implemented |
| Report history | Implemented |
| Report comparison | Implemented |
| PDF generation | Implemented |

(Optional future enhancements)

| Feature | Future possibility |
|--------|--------|
| User registration and login | Optional |
| Separate administrator dashboard | Not included in current scope |
| Doctor dashboard | Not included in current scope |
| Multi-user data isolation | Future enhancement |
| Cloud-based medical record storage | Future enhancement |
| Additional report categories | Future enhancement |
| Advanced multilingual support | Future enhancement |
| Integration with hospital systems | Future enhancement |

**A documentation accuracy note\:** The core features above are present in the project history we've established. The detailed sub-requirements are the intended functional specifications; individual edge cases, supported file extensions, persistence guarantees and comparison behaviour should still be verified against the current source code before declaring every sub-requirement fully implemented.

In particular, report history should not automatically be described as secure, permanent, patient-specific cloud storage. That requires separate verification.

---

# 6.7 Functional Requirements Acceptance Criteria

These criteria will help us test the application later.

| Test ID | Expected result |
|--------|--------|
| TC-01 | Supported medical report uploads successfully. |
| TC-02 | OCR extracts available report text. |
| TC-03 | Extracted health parameters are displayed. |
| TC-04 | Available reference ranges are used for classification. |
| TC-05 | Missing or unreliable reference information results in Unknown. |
| TC-06 | Chatbot accepts questions and generates responses. |
| TC-07 | Previously processed reports are accessible through history. |
| TC-08 | Selected reports can be compared. |
| TC-09 | PDF analysis summary can be generated and downloaded. |

These are proposed acceptance tests; passing them will require actual execution and verification.

# 6.8 Final FRS Conclusion

The Functional Requirements Specification establishes the expected functionality of Medical Report AI as a single-user-oriented AI-powered medical report analysis and management application.

It defines seven primary functional modules covering report uploading, OCR extraction, health parameter analysis, RAG-based conversational assistance, report history, report comparison and PDF generation.

The application focuses on simplifying medical report understanding while maintaining the distinction between extracted information, automated parameter classification and AI-generated educational explanations.

(Stage 6 – FRS completed)

---

## Next: Stage 7 – Non-Functional Requirements

Now we need to define how well the application should operate, rather than what operations it performs.

We'll cover\:

1. Performance – processing time and chatbot response.
2. Reliability – handling extraction errors and missing information.
3. Usability – simple interface for general users.
4. Security and privacy – protection of medical documents.
5. Maintainability – modular Python architecture.
6. Scalability – future expansion of report types.
7. Accuracy – OCR extraction and reference-range classification.
8. Compatibility – supported document formats and operating environments.

**One important distinction\:** Functional requirements describe what Medical Report AI does. Non-functional requirements describe the quality, reliability and constraints under which it does it.

We'll keep these aligned with your existing Streamlit, Python, EasyOCR, FAISS and Ollama implementation, without pretending that optional security or cloud features are already implemented.

**chatgpt**: Proceed to **Stage 7: Non-Functional Requirements (NFR)** for my existing MCA final-year project, Medical Report AI.



Prepare a professional Non-Functional Requirements document covering:

1. Performance
2. Reliability
3. Usability
4. Security and Privacy
5. Maintainability
6. Scalability
7. Accuracy and consistency
8. Compatibility

Important instructions:

- Keep every requirement aligned with the existing Python and Streamlit application.
- Consider the actual technologies: EasyOCR, LangChain, FAISS, Sentence Transformers, Ollama and Qwen2.5:3B.
- Do not invent performance benchmarks, response times, accuracy percentages or security guarantees.
- Clearly distinguish implemented qualities, technical limitations and future improvements.
- Do not claim enterprise-level security, encryption, authentication, cloud storage or multi-user isolation unless verified in the existing implementation.
- Account for OCR errors, missing reference ranges, Unknown classifications and possible AI-generated inaccuracies.
- Explain how each non-functional requirement can be verified through practical testing.
- Present the result in professional documentation format using requirement IDs, descriptions and verification methods.

Do not redesign the application or introduce features outside its existing scope.

**answer:** # Stage 7: Non-Functional Requirements (NFR)

**Project\:** Medical Report AI
**Document\:** Non-Functional Requirements Specification
**Version\:** 1.0
**Project Type\:** MCA Final-Year Project
**Application\:** Python-based AI-powered Web Application

## 7.1 Introduction

Non-Functional Requirements (NFRs) define the quality attributes, operational constraints, and expected behaviour of a software application.

While Functional Requirements describe what Medical Report AI does, Non-Functional Requirements describe how reliably, efficiently, securely, and consistently those functions should operate.

Medical Report AI uses Python and Streamlit for its web application, EasyOCR for text extraction, LangChain for language-model integration, FAISS for vector-based retrieval, Sentence Transformers for embeddings, and Ollama with Qwen2.5:3B for AI-generated responses.

The NFR document focuses on these existing technologies and their practical limitations.

## 7.2 NFR Classification

The requirements are divided into eight categories\:

| Category | Requirement IDs |
|--------|--------|
| Performance | NFR-01 |
| Reliability | NFR-02 |
| Usability | NFR-03 |
| Security and Privacy | NFR-04 |
| Maintainability | NFR-05 |
| Scalability | NFR-06 |
| Accuracy and Consistency | NFR-07 |
| Compatibility | NFR-08 |

**Status terminology used in this document\:**

- **Existing capability\:** Supported by the current implementation or architecture.
- **Quality expectation\:** A quality the system should demonstrate, subject to testing.
- **Limitation\:** A known technical constraint or potential failure condition.
- **Future improvement\:** An enhancement not claimed as currently implemented.

---

# 7.3 Performance Requirements

### Description

The application should process uploaded medical reports, perform OCR extraction, analyze health parameters, retrieve relevant information, and generate chatbot responses without unnecessary processing overhead.

Performance depends on the document size, OCR complexity, available system memory, processor capability, and local language-model execution.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-01.1 | The application should process supported medical reports without unnecessary delays. | Upload and process different sample PDF and image reports; record processing duration. |
| NFR-01.2 | OCR processing should handle supported documents within the available system resources. | Test reports with different page counts, image resolutions and layouts. |
| NFR-01.3 | Health parameter analysis should process extracted data efficiently. | Test reports containing different numbers of extracted parameters and observe processing behaviour. |
| NFR-01.4 | The RAG chatbot should retrieve relevant information and generate responses without unnecessary repeated processing. | Submit multiple questions and observe retrieval and generation behaviour. |
| NFR-01.5 | The application should manage memory and computational resources appropriately during processing. | Monitor CPU, RAM and GPU usage, where applicable, during OCR and chatbot operations. |

**Existing technical considerations**

- EasyOCR requires computational resources for text recognition.
- Sentence Transformers performs embedding generation.
- FAISS performs vector similarity retrieval.
- Ollama executes the Qwen2.5:3B language model locally.
- Large documents and repeated AI requests may increase resource consumption.

**Limitation\:** Chatbot response times and OCR processing speeds depend heavily on the hardware and document characteristics. No fixed response-time guarantee is established.

---

# 7.4 Reliability Requirements

### Description

The application should handle processing errors, incomplete information, unavailable resources and unexpected inputs without producing misleading medical information.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-02.1 | The application should handle supported and unsupported document inputs appropriately. | Upload valid, invalid, corrupted and unsupported files. |
| NFR-02.2 | The OCR module should handle documents where some text or parameters cannot be extracted. | Test low-quality scans, unclear text and incomplete reports. |
| NFR-02.3 | The analysis module should avoid assigning unsupported classifications when reference information is unavailable. | Test parameters with missing, incomplete or unclear reference ranges and verify Unknown status. |
| NFR-02.4 | The application should handle chatbot failures without incorrectly presenting failed requests as successful responses. | Test when Ollama is unavailable or the model cannot be loaded. |
| NFR-02.5 | The report history module should preserve and retrieve available records according to its implemented storage mechanism. | Upload reports, revisit history and verify the associated stored information. |
| NFR-02.6 | The application should handle missing or incompatible information during report comparison. | Compare reports containing missing parameters or incompatible units. |
| NFR-02.7 | PDF generation should handle missing analysis information and document-generation errors appropriately. | Test PDF generation with complete and incomplete report data. |

**Important reliability principle**

The system must distinguish between\:

- Information successfully extracted.
- Information that could not be extracted.
- Information that is available but insufficient for analysis.
- Information that cannot be reliably classified.

An unavailable reference range must not be replaced with an assumed range simply to generate a classification.

# 7.5 Usability Requirements

### Description

The application should provide a simple and understandable interface for general users and patients who may not have technical or medical knowledge.

Streamlit provides the existing web interface through which users interact with the application's different modules.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-03.1 | The application should provide a simple and user-friendly interface. | Ask users to perform common tasks and observe navigation difficulties. |
| NFR-03.2 | Medical report uploading should be accessible through the application interface. | Verify that users can locate and use the upload facility. |
| NFR-03.3 | Extracted medical information should be displayed in a structured and readable format. | Examine the analysis dashboard using sample reports. |
| NFR-03.4 | Health parameter classifications should be visually distinguishable. | Verify the display of Normal, High, Low and Unknown statuses. |
| NFR-03.5 | Chatbot interactions should allow users to submit questions and read generated responses easily. | Perform multiple chatbot interactions and evaluate interface clarity. |
| NFR-03.6 | Historical reports and comparison results should be presented understandably. | Test report history navigation and comparison displays. |
| NFR-03.7 | Generated PDF summaries should have a readable and organized layout. | Open generated PDFs and inspect their formatting. |

**Existing capability\:** The application provides a Streamlit dashboard containing report analysis, history, comparison and chatbot interfaces.

**Quality consideration\:** Medical terminology should be explained in simple language wherever explanatory information is generated.

**Limitation\:** Usability is partly subjective and should be evaluated through practical user testing.

---

# 7.6 Security and Privacy Requirements

### Description

Medical reports contain sensitive personal and health-related information. Therefore, the application should handle uploaded documents and associated analysis information carefully.

Security requirements must reflect the actual implementation. We should not claim that the application provides enterprise-level security or guarantees confidentiality without verification.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-04.1 | The application should process uploaded medical documents only for the intended application operations. | Inspect the processing workflow and identify where uploaded documents and extracted information are used. |
| NFR-04.2 | The application should avoid unintentionally exposing medical report information through its interface or generated outputs. | Inspect application screens, logs and generated PDF documents for unintended disclosure. |
| NFR-04.3 | The application should handle stored report files and history information carefully. | Inspect the history storage location, file permissions and access behaviour. |
| NFR-04.4 | The application should avoid exposing sensitive information through error messages. | Trigger processing errors and examine displayed messages and logs. |
| NFR-04.5 | External service or model dependencies should be evaluated for their data-handling behaviour. | Inspect network requests and model integration configuration. |

### Existing implementation and limitations

The project uses a local Python and Streamlit execution environment, with Ollama running the language model locally.

This provides a local-processing architecture for the configured model workflow, but it does not establish that every part of the application is completely offline or that all information remains local under every configuration.

The existing project history also establishes that report-history information is stored locally.

The following security properties should not be claimed without further implementation evidence\:

| Security feature | Documentation status |
|--------|--------|
| User authentication | Not established as implemented |
| Role-based access control | Not established |
| Multi-user data isolation | Not established |
| Encryption at rest | Not verified |
| Encryption in transit | Not verified |
| Cloud backup | Not established |
| Secure deletion | Not verified |
| Enterprise-level security | Not established |

**Future improvements**

- Authentication and access control.
- Encryption of stored medical documents.
- Secure backup and recovery.
- User-specific data isolation.
- More comprehensive privacy and security testing.

These are possible future enhancements, not current project capabilities.

---

# 7.7 Maintainability Requirements

### Description

The application should maintain a modular structure that allows developers to understand, debug, modify and improve individual components without unnecessarily affecting unrelated functionality.

The existing application uses separate Python modules for OCR, report history, parameter analysis, comparison, PDF generation and RAG chatbot functionality.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-05.1 | The application should maintain separation between major functional modules. | Inspect the project folder structure and module responsibilities. |
| NFR-05.2 | Individual modules should be understandable and maintainable. | Review Python functions, classes, naming conventions and code organization. |
| NFR-05.3 | Changes to one module should minimize unintended effects on other modules. | Modify or test individual modules and perform regression testing. |
| NFR-05.4 | External dependencies should be identifiable and manageable. | Inspect dependency files and installed package versions. |
| NFR-05.5 | The application should support debugging through appropriate error reporting. | Introduce controlled failures and inspect diagnostic messages. |
| NFR-05.6 | The project should support version tracking and source-code management. | Verify Git history, repository commits and working-tree status. |

**Existing implementation**

The project has a modular Python structure, including\:

- `frontend/app.py`
- `frontend/ocr_service.py`
- `frontend/health_recommendations.py`
- `frontend/history.py`
- `frontend/report_comparison.py`
- `frontend/pdf_generator.py`
- `ai-service/rag/connect_memory_with_llm.py`
- `ai-service/ml/`

Git and GitHub are used for version control.

**Limitation\:** Modular organization improves maintainability, but code quality, documentation, testing coverage and dependency management still require ongoing evaluation.

---

# 7.8 Scalability Requirements

### Description

The application should have a structure that allows future expansion of supported laboratory parameters, report formats and AI-assisted functionalities without requiring a complete redesign.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-06.1 | The application should support extending its parameter extraction logic. | Add test cases for additional laboratory parameters and evaluate existing functionality. |
| NFR-06.2 | The application should allow improvements to OCR processing for different report layouts. | Test additional report samples with different layouts and terminology. |
| NFR-06.3 | The RAG architecture should support updates to its knowledge base. | Add or update knowledge-base documents and verify retrieval behaviour. |
| NFR-06.4 | The application should support improvements to report-history and comparison modules. | Test additional historical records and parameter combinations. |
| NFR-06.5 | The modular architecture should allow future integration of additional medical report categories. | Evaluate the impact of introducing a new report category through controlled development tests. |

**Existing capability**

The modular Python architecture, FAISS-based retrieval and separate functional modules provide a foundation for future expansion.

**Current limitations**

- Local computational resources constrain processing capacity.
- Qwen2.5:3B requires suitable resources for local execution.
- OCR performance may vary across report formats.
- FAISS retrieval quality depends on the embeddings, indexed content and retrieval configuration.
- The existing application is not established as a distributed or multi-user system.

**Future improvements**

Support for additional diagnostic reports, more advanced document-processing strategies, and larger-scale deployment can be considered in later versions.

---

# 7.9 Accuracy and Consistency Requirements

### Description

Accuracy and consistency are particularly important because Medical Report AI processes medical information.

The application should preserve the distinction between extracted information, rule-based classifications and AI-generated explanations.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-07.1 | OCR-extracted information should be evaluated against the original medical document. | Compare extracted text and values with manually verified sample reports. |
| NFR-07.2 | Extracted parameter values should retain their corresponding measurement units wherever available. | Compare extracted parameter-unit pairs against source documents. |
| NFR-07.3 | Parameter classifications should use the corresponding available reference ranges. | Test known values below, within and above supplied reference ranges. |
| NFR-07.4 | Missing or unreliable reference information should not produce unsupported classifications. | Test reports with missing, unclear or incomplete reference ranges and verify Unknown status. |
| NFR-07.5 | The system should handle different parameter naming conventions where supported by its mapping logic. | Test equivalent parameter names across different report samples. |
| NFR-07.6 | Report comparison should use corresponding and compatible parameter information. | Compare reports containing different units, names and missing parameters. |
| NFR-07.7 | AI-generated chatbot responses should be evaluated for relevance and consistency with available source information. | Compare chatbot responses against known report facts and verified reference information. |
| NFR-07.8 | The system should avoid presenting uncertain or incomplete information as verified medical conclusions. | Test ambiguous OCR results and incomplete chatbot context. |

### Important technical considerations

**A. OCR accuracy**

EasyOCR may encounter difficulties with\:

- Blurred or low-resolution images.
- Unusual fonts and layouts.
- Tables with closely spaced columns.
- Handwritten entries.
- Poor contrast or overlapping text.

Extracted values should therefore be validated against the original document.

**B. Reference-range consistency**

The application should prioritize the reference range available in the uploaded report.

For example\:

| Parameter | Value | Reference range | Status |
|--------|--------|--------|--------|
| Hemoglobin | 10.2 | 12–16 | Low |
| Glucose | 160 | 70–140 | High |
| WBC | 7,500 | 4,000–11,000 | Normal |
| Example parameter | 5.2 | Unavailable | Unknown |

Illustrative examples only. Reference ranges are not universal medical standards.

**C. RAG chatbot accuracy**

The RAG architecture does not guarantee that every answer is correct.

LangChain coordinates retrieval and language-model interactions, FAISS retrieves relevant vector representations, Sentence Transformers generates embeddings, and Ollama executes Qwen2.5:3B.

Errors may occur due to\:

- Missing information in the knowledge base.
- Irrelevant retrieved documents.
- Incomplete report context.
- Language-model hallucinations.
- Incorrect interpretation of extracted values.

An important existing observation from project testing is that the chatbot has previously omitted some extracted parameters when answering questions about a report. This makes report-grounded chatbot evaluation an important outstanding quality task.

**Recommended verification\:** Prepare a test set of known questions with expected answers, including questions about individual extracted parameters and the complete set of available report values.

No fixed OCR accuracy, classification accuracy or chatbot correctness percentage should be claimed until measured through a documented evaluation.

---

# 7.10 Compatibility Requirements

### Description

The application should operate with its required Python environment, dependencies, supported document inputs and local AI infrastructure.

| Requirement ID | Requirement description | Verification method |
|--------|--------|--------|
| NFR-08.1 | The application should operate in a compatible Python environment with its required dependencies installed. | Create the project environment and verify package imports. |
| NFR-08.2 | The Streamlit application should run in a supported web browser. | Launch the application and test its main interfaces in supported browsers. |
| NFR-08.3 | The OCR module should process supported image and document inputs. | Test the file formats accepted by the actual upload and OCR implementation. |
| NFR-08.4 | The RAG chatbot should operate with its configured LangChain, FAISS, Sentence Transformers and Ollama dependencies. | Verify model loading, embedding generation, vector retrieval and response generation. |
| NFR-08.5 | The application should operate with its required PDF-generation dependencies. | Generate and open PDF summaries in a PDF reader. |
| NFR-08.6 | The application should operate within the available hardware and operating-system environment. | Run the application and monitor its dependencies and resource usage. |

### Existing technical environment

| Component | Existing technology |
|--------|--------|
| Programming language | Python |
| Web framework | Streamlit |
| OCR | EasyOCR |
| Image processing | Pillow |
| AI orchestration | LangChain |
| Vector database | FAISS |
| Embedding model | Sentence Transformers – all-MiniLM-L6-v2 |
| Local model runtime | Ollama |
| Language model | Qwen2.5:3B |
| PDF generation | ReportLab |
| Version control | Git and GitHub |

**Existing environment observation\:** The project has previously been run successfully on Windows using a Python 3.11 virtual environment (`.venv-ai`\). Streamlit, EasyOCR, Pillow and the RAG module imports were verified in that environment.

**Limitations**

- The application requires compatible Python packages and dependencies.
- The local chatbot requires Ollama and the configured model.
- Model execution depends on available hardware resources.
- Different browsers and operating systems may exhibit different behaviour.
- Support for a document format must be confirmed through the actual upload and processing implementation, rather than assumed.

---

# 7.11 Consolidated NFR Document

For your final project documentation, here is the complete requirement index.

| Category | Requirement IDs | Main quality attribute |
|--------|--------|--------|
| Performance | NFR-01.1–01.5 | Processing efficiency |
| Reliability | NFR-02.1–02.7 | Error handling and dependable operation |
| Usability | NFR-03.1–03.7 | User-friendly interaction |
| Security and Privacy | NFR-04.1–04.5 | Responsible information handling |
| Maintainability | NFR-05.1–05.6 | Modular code and easier maintenance |
| Scalability | NFR-06.1–06.5 | Future extensibility |
| Accuracy and Consistency | NFR-07.1–07.8 | Correct extraction and analysis |
| Compatibility | NFR-08.1–08.6 | Environment and dependency compatibility |

## 7.12 Overall NFR Implementation Status

This table distinguishes existing capabilities from properties that still need verification.

| Category | Current assessment |
|--------|--------|
| Performance | Operational, benchmarks not established |
| Reliability | Core workflows operational; edge cases need testing |
| Usability | Streamlit interface implemented |
| Security and Privacy | Local execution/storage observed; security guarantees unverified |
| Maintainability | Modular Python architecture implemented |
| Scalability | Extensible foundation; large-scale scalability unverified |
| Accuracy and Consistency | Basic analysis implemented; OCR and chatbot validation need further testing |
| Compatibility | Windows/Python 3.11 environment previously verified |

## 7.13 Conclusion

The Non-Functional Requirements Specification establishes the quality expectations and technical constraints of Medical Report AI.

It emphasizes reliable OCR extraction, report-specific health parameter classification, understandable chatbot responses, appropriate error handling, maintainable Python modules, responsible handling of medical information, and compatibility with the existing AI infrastructure.

The document also recognizes that OCR, vector retrieval and language-model responses have inherent limitations. Therefore, practical testing and validation are necessary before making claims about system accuracy, performance or security.

(Stage 7 – NFR completed)

---

# Project Planning Progress

## Medical Report AI – Requirements Planning

Stages completed **7 of 9**

Problem Identification

Problem Statement

Project Objectives

Existing System Analysis

Proposed System

Functional Requirements (FRS)

Non-Functional Requirements (NFR)

---

Project Scope

Expected Outcomes

## Next: Stage 8 – Project Scope

In the next stage, we'll formally establish\:

1. What Medical Report AI includes.
2. What is outside the current project scope.
3. Supported initial medical report categories.
4. Existing technology and infrastructure boundaries.
5. Current system limitations.
6. Possible future enhancements.

One distinction will be especially important: **we'll document what your application currently does separately from what it could support in future versions.**

This will keep your MCA project synopsis, SRS, implementation and final presentation technically consistent.

**chatgpt:** Proceed to **Stage 8: Project Scope** for my existing MCA final-year project, Medical Report AI.



Prepare a professional Project Scope document covering:

1. Project overview and purpose.
2. Features and functionalities included in the current implementation.
3. Features explicitly excluded from the current scope.
4. Initial medical report coverage.
5. Technology and infrastructure boundaries.
6. Current technical and operational limitations.
7. Future enhancements, clearly separated from existing functionality.
8. Project deliverables.

Important instructions:

- Base the scope on the existing Medical Report AI project, not a newly designed application.
- Include the existing modules: report upload, EasyOCR extraction, health parameter analysis, RAG chatbot, report history, report comparison and PDF generation.
- Keep the initial focus on blood and laboratory reports.
- Do not assume every medical report format or file extension is supported.
- Do not introduce doctor/admin dashboards, user authentication, hospital integration or multi-user functionality as existing features.
- Clearly distinguish implemented features, excluded features and future possibilities.
- Mention that the application provides informational assistance, not medical diagnosis or treatment.
- Do not invent implementation details, performance claims or capabilities that have not been verified.

Present the result in a structured, professional format suitable for MCA final-year project documentation.

**answer:** # Stage 8: Project Scope

**Project\:** Medical Report AI
**Document\:** Project Scope Specification
**Version\:** 1.0
**Academic Programme\:** MCA Final Year
**Project Category\:** AI-Powered Healthcare Web Application

## 8.1 Project Overview and Purpose

Medical Report AI is an AI-powered web application developed to simplify the understanding and management of medical laboratory reports for general users and patients.

The application aims to reduce the difficulty associated with interpreting medical terminology, numerical health parameters, measurement units, and laboratory reference ranges.

It allows users to upload supported medical reports, extract relevant information using Optical Character Recognition (OCR), analyze available health parameters, and understand medical information through an AI-powered conversational interface.

In addition to individual report analysis, the application provides facilities for maintaining report history, comparing previously processed reports, and generating downloadable PDF analysis summaries.

The initial project focuses on blood and laboratory reports, including commonly used parameters from Complete Blood Count (CBC), glucose tests, lipid profiles, and other relevant laboratory investigations.

The application is intended to provide informational assistance and support medical report understanding. It is not designed to replace healthcare professionals or provide definitive medical diagnoses or treatment recommendations.

## 8.2 Project Objectives Within Scope

The project focuses on achieving the following objectives\:

1. Automate the extraction of relevant information from supported medical reports using OCR.
2. Analyze available health parameters using corresponding reference ranges.
3. Present medical information in a structured and understandable format.
4. Provide RAG-based conversational assistance for medical terminology and report-related questions.
5. Maintain access to previously processed medical reports.
6. Enable comparison of health parameters across multiple reports.
7. Generate downloadable PDF summaries of medical report analysis.
8. Maintain a modular Python-based application structure that supports future improvements.

---

# 8.3 Features Included in the Current Implementation

The following features constitute the core scope of the existing Medical Report AI application.

(Existing project functionality)

## 8.3.1 Medical Report Upload

**Description\:** The application provides an interface through which users can upload supported medical reports for processing.

**Included functionality\:**

- Upload supported report documents.
- Pass uploaded documents to the OCR processing module.
- Initiate the report-analysis workflow.
- Display appropriate processing information where supported.

**Relevant modules\:**

- `frontend/app.py`
- `frontend/ocr_service.py`

## 8.3.2 OCR-Based Information Extraction


**Description\:** The application uses EasyOCR to extract text from supported medical report documents.

**Included functionality\:**

- Extract text from supported report images and document inputs.
- Identify available medical parameter names.
- Extract corresponding numerical values where recognized.
- Identify associated units and reference ranges where available.
- Process different report layouts to the extent supported by the extraction logic.

**Relevant module\:** `frontend/ocr_service.py`

**Scope boundary\:** Extraction accuracy depends on document quality, layout, and the OCR and parsing logic. Perfect extraction from every laboratory report is not guaranteed.

## 8.3.3 Health Parameter Analysis


**Description\:** The application analyzes extracted health parameters and presents their classifications.

**Included functionality\:**

- Process extracted health parameter values.
- Use available laboratory reference ranges for classification.
- Display the four existing statuses\:
  
  - Normal
  - High
  - Low
  - Unknown
- Present available explanatory information.
- Avoid speculative interpretation when the required reference information is unavailable.

**Relevant modules\:**

- `frontend/app.py`
- `frontend/health_recommendations.py`
- `ai-service/ml/predict.py`

**Scope boundary\:** The classification feature provides informational analysis. It does not establish a clinical diagnosis. Experimental ML-related functionality must remain distinguished from report-specific reference-range classification.

## 8.3.4 AI-Powered Chatbot


**Description\:** The application includes a Retrieval-Augmented Generation (RAG)-based chatbot that helps users understand medical terminology and relevant health information.

**Included functionality\:**

- Accept user questions.
- Retrieve relevant information from the configured knowledge base.
- Generate conversational responses using the integrated language model.
- Explain relevant medical concepts.
- Support English and Roman Hinglish language-handling logic.
- Provide report-related assistance where relevant report context is available.

**Relevant module\:** `ai-service/rag/connect_memory_with_llm.py`

**Technology\:**

- LangChain
- FAISS
- Sentence Transformers
- Ollama
- Qwen2.5:3B

**Scope boundary\:** Chatbot responses are AI-generated informational explanations. They may be inaccurate or incomplete and are not a substitute for professional medical advice.

## 8.3.5 Medical Report History


**Description\:** The application includes a report history facility for accessing previously processed reports.

**Included functionality\:**

- Maintain available report-history records.
- Display previously processed reports.
- Access available historical report information.
- Retrieve associated analysis information supported by the history implementation.

**Relevant modules\:**

- `frontend/history.py`
- `frontend/report_history/`
- `frontend/app.py`

**Scope boundary\:** This describes the existing report-history mechanism, not a cloud-based medical record management service or guaranteed permanent storage system.

## 8.3.6 Medical Report Comparison


**Description\:** The application allows users to compare health parameter information across previously processed medical reports.

**Included functionality\:**

- Select multiple available reports for comparison.
- Identify corresponding health parameters.
- Display available parameter values from selected reports.
- Show changes in parameter values.
- Handle missing parameter information where supported.

**Relevant module\:**

- `frontend/report_comparison.py`
- `frontend/app.py`

**Scope boundary\:** Comparisons should be made only between corresponding and sufficiently compatible parameters. Differences in units, naming conventions, and missing reference information must be considered before drawing conclusions.

## 8.3.7 PDF Report Generation


**Description\:** The application provides functionality to generate downloadable PDF summaries of medical report analysis.

**Included functionality\:**

- Generate PDF analysis documents.
- Include available extracted medical information.
- Include health parameter classifications.
- Present relevant analysis information.
- Provide downloadable PDF output.

**Relevant modules\:**

- `frontend/pdf_generator.py`
- `frontend/app.py`

**Technology\:** ReportLab.

**Scope boundary\:** PDF generation is intended for presenting analysis information. It does not represent an officially certified medical document.

---

# 8.4 Features Explicitly Excluded from Current Scope

The following functionalities are not part of the current Medical Report AI implementation and are excluded from the initial project scope.

(Not included in current version)

| No. | Excluded feature | Explanation |
|--------|--------|--------|
| 1 | Doctor dashboard | No separate doctor interface or doctor-specific workflow. |
| 2 | Administrator dashboard | No separate administrative management interface. |
| 3 | User authentication | User registration and login are not established as implemented. |
| 4 | Multi-user functionality | The application is not established as a multi-user system with isolated patient records. |
| 5 | Hospital integration | No direct integration with hospital information systems. |
| 6 | Laboratory integration | No direct connection to external diagnostic laboratory systems. |
| 7 | Medical diagnosis | The application does not provide definitive clinical diagnoses. |
| 8 | Treatment recommendations | The application is not intended to prescribe medicines or treatment plans. |
| 9 | Prescription management | Uploading, generating or managing medical prescriptions is outside the initial scope. |
| 10 | Emergency medical services | No emergency detection, emergency notifications or emergency response functionality. |
| 11 | Live doctor consultation | No video consultations or direct doctor communication. |
| 12 | Wearable-device integration | No direct integration with smartwatches or medical monitoring devices. |

These exclusions keep the project focused on medical report understanding and management rather than attempting to build a complete hospital or patient-management system.

---

# 8.5 Initial Medical Report Coverage

The initial version focuses on blood and laboratory reports.

The application is intended to process commonly encountered laboratory parameters where the required information can be extracted reliably.

## 8.5.1 Supported report categories within the initial scope

| Category | Examples of parameters |
|--------|--------|
| Complete Blood Count (CBC) | Hemoglobin, RBC, WBC, Platelets, HCT, MCV |
| Blood Glucose Tests | Fasting Blood Sugar, Glucose, HbA1c |
| Lipid Profile | Total Cholesterol, HDL, LDL, Triglycerides |
| Kidney Function Tests | Creatinine, Urea, Uric Acid |
| Liver Function Tests | ALT, AST, Bilirubin, Albumin |
| Other Laboratory Parameters | Calcium and other supported laboratory values |

These are the intended initial coverage areas, not a guarantee that every parameter in every report will be extracted successfully.

## 8.5.2 Document format considerations

The application is intended to handle supported medical report documents with varying layouts.

However\:

- Not every PDF or image format is guaranteed to be supported.
- Scanned documents may produce different OCR results depending on image quality.
- Different laboratories may use different names for equivalent parameters.
- Measurement units may differ.
- Reference ranges may vary across laboratories.
- Missing or unclear information must not be treated as verified information.

The application should prioritize extracted report-specific reference ranges rather than assuming fixed universal values.

## 8.5.3 Future report expansion

Additional report categories, such as other diagnostic or medical investigation reports, may be considered in future versions after suitable extraction and analysis logic is developed.

They are not included as guaranteed capabilities of the current version.

---

# 8.6 Technology and Infrastructure Boundaries

The project is based on an existing Python and Streamlit architecture.

The scope is limited to the technologies and infrastructure currently integrated into the application.

## 8.6.1 Existing technology stack

| Layer | Technology | Purpose |
|--------|--------|--------|
| Application interface | Streamlit | Web-based user interface |
| Programming language | Python | Application development |
| OCR processing | EasyOCR | Medical document text extraction |
| Image processing | Pillow | Image handling |
| AI orchestration | LangChain | LLM and retrieval integration |
| Vector database | FAISS | Similarity-based information retrieval |
| Embeddings | Sentence Transformers | Text embedding generation |
| Language model runtime | Ollama | Local language-model execution |
| Language model | Qwen2.5:3B | Conversational response generation |
| PDF generation | ReportLab | PDF document creation |
| Version control | Git and GitHub | Source-code management |

## 8.6.2 Infrastructure boundaries

The current application operates using a Python environment and local AI infrastructure.

The following boundaries apply\:

1. The Streamlit application requires a compatible Python environment.
2. OCR processing depends on EasyOCR and available computational resources.
3. Chatbot functionality depends on the configured Ollama installation and Qwen2.5:3B model.
4. RAG functionality depends on the configured embedding model and FAISS index.
5. PDF generation depends on the relevant Python libraries.
6. Application behaviour depends on compatible package versions and configuration.

The current architecture does not establish a requirement for cloud-based AI services, cloud databases, distributed processing or external hospital APIs.

**Deployment clarification\:** The project has a GitHub repository and has previously been deployed through Streamlit hosting. However, the complete application workflow still depends on its local AI infrastructure and configured dependencies. A public web interface alone does not establish that all chatbot functionality is available in a remote deployment.

---

# 8.7 Current Technical and Operational Limitations

A professional project scope should clearly identify limitations rather than promise capabilities beyond the implementation.

| No. | Limitation | Impact |
|--------|--------|--------|
| 1 | OCR extraction errors | Incorrect text or numerical values may be extracted. |
| 2 | Different report layouts | Extraction may be less reliable for unfamiliar layouts. |
| 3 | Missing reference ranges | Parameters may receive Unknown classification. |
| 4 | Different measurement units | Direct numerical comparisons may be misleading. |
| 5 | Local model dependency | Chatbot operation depends on Ollama and model availability. |
| 6 | Hardware dependency | OCR and LLM processing require available computational resources. |
| 7 | RAG retrieval limitations | Relevant information may not always be retrieved. |
| 8 | AI-generated inaccuracies | Chatbot responses may contain incorrect or incomplete explanations. |
| 9 | Limited report coverage | Additional diagnostic report categories are not guaranteed to be supported. |
| 10 | Security limitations | Authentication, multi-user isolation and encryption guarantees are not established. |
| 11 | Storage limitations | Report history is dependent on the existing storage implementation and environment. |
| 12 | Experimental ML functionality | ML-related outputs must not be treated as clinically validated predictions. |

### Important operational boundary

Medical Report AI is an informational assistance application.

It does not\:

- Confirm the presence or absence of a disease.
- Replace a doctor's interpretation.
- Prescribe medicines.
- Recommend treatment as a substitute for clinical consultation.
- Guarantee that every OCR-extracted value is correct.

Users should consult qualified healthcare professionals for medical decisions.

---

# 8.8 Future Enhancements

The following features may be considered in future versions. They are not part of the existing implementation unless separately developed and verified.

| No. | Proposed enhancement | Potential benefit |
|--------|--------|--------|
| 1 | User authentication | Personalized access to application records. |
| 2 | Multi-user data isolation | Separate records for different users. |
| 3 | Doctor dashboard | Professional review of shared medical reports. |
| 4 | Administrator dashboard | Administrative application management. |
| 5 | Cloud storage | Remote storage and access to reports. |
| 6 | Additional report categories | Support for a wider range of medical documents. |
| 7 | Advanced OCR and document parsing | Improved extraction from complex laboratory layouts. |
| 8 | Improved chatbot grounding | Better use of extracted report information in responses. |
| 9 | Multilingual explanations | Support for additional languages. |
| 10 | Hospital and laboratory integration | Access to medical records from connected providers. |
| 11 | Advanced historical visualizations | More detailed tracking of parameter changes. |
| 12 | Automated security improvements | Stronger protection of sensitive medical information. |

These enhancements can be considered after evaluating their technical feasibility, privacy implications and development requirements.

---

# 8.9 Project Deliverables

The following deliverables define the expected outputs of the MCA final-year project.

| No. | Deliverable | Description |
|--------|--------|--------|
| 1 | Working web application | Medical Report AI application developed using Python and Streamlit. |
| 2 | OCR processing module | Medical report text extraction using EasyOCR. |
| 3 | Health parameter analysis module | Analysis and classification of available laboratory parameters. |
| 4 | AI chatbot module | RAG-based conversational assistance. |
| 5 | Report history module | Access to previously processed reports. |
| 6 | Report comparison module | Comparison of available health parameters across reports. |
| 7 | PDF generation module | Downloadable medical report analysis summaries. |
| 8 | Source code repository | Project source code maintained using Git and GitHub. |
| 9 | Project documentation | Requirements, design, implementation, testing and project report documentation. |
| 10 | Testing and demonstration | Demonstration of the implemented application using sample medical reports. |

---

# 8.10 Final Project Scope Summary

# Medical Report AI – Scope at a Glance

(Current project scope)

**Project purpose**

Simplify medical report understanding and management for general users and patients.

---

**Primary user**

General User / Patient.

---

**Initial coverage**

Blood and laboratory reports, including CBC, glucose, lipid profile and other supported laboratory parameters.

---

**Seven core modules**

1. Report Upload
2. EasyOCR Extraction
3. Health Parameter Analysis
4. RAG-Based Chatbot
5. Report History
6. Report Comparison
7. PDF Generation

---

**Technology foundation**

Python, Streamlit, EasyOCR, LangChain, FAISS, Sentence Transformers, Ollama, Qwen2.5:3B and ReportLab.

---

**Explicit exclusions**

Doctor/admin dashboards, authentication, multi-user functionality, hospital integration, diagnosis and treatment.

---

**Future direction**

Additional report categories, stronger security, improved document processing and expanded AI capabilities.

## 8.11 Final Scope Statement

Medical Report AI is an AI-powered web application developed to simplify the understanding and management of blood and laboratory medical reports. The system provides functionalities for uploading supported medical reports, extracting information through OCR, analyzing health parameters using available reference ranges, and providing conversational assistance through a RAG-based chatbot.

The application also enables users to access previously processed reports, compare health parameter values across multiple reports, and generate downloadable PDF analysis summaries.

The initial scope focuses on general users and patients and does not include separate doctor or administrator interfaces, user authentication, multi-user management, direct hospital integration, or clinical diagnosis and treatment functionalities.

The application is built using Python and Streamlit, supported by EasyOCR, LangChain, FAISS, Sentence Transformers, Ollama and Qwen2.5:3B. Its modular architecture provides a foundation for future improvements and expansion into additional medical report categories.

(Stage 8 – Project Scope completed)

---

# Project Planning Progress

## Medical Report AI – Planning Status

Completed stages **8 / 9**

Problem Identification

Problem Statement

Project Objectives

Existing System Analysis

Proposed System

Functional Requirements

Non-Functional Requirements

Project Scope

---

**Stage 9 – Expected Outcomes** (Next)

## Next: Stage 9 – Expected Outcomes

Our final requirements-planning stage will define\:

1. Expected functional outcomes.
2. Expected technical outcomes.
3. Expected user benefits.
4. Expected AI and OCR outcomes.
5. Expected academic and practical contributions.
6. Measurable project success criteria.
7. Final project completion criteria.

After Stage 9, we'll have a complete requirements-planning foundation for Medical Report AI, which can be consolidated into a professional MCA project proposal and Software Requirements Specification (SRS).

**chatgpt:** Proceed to **Stage 9: Expected Outcomes** for my existing MCA final-year project, Medical Report AI.



Prepare a professional Expected Outcomes document covering:

1. Expected functional outcomes of the seven existing modules.
2. Expected technical outcomes.
3. Expected benefits for general users and patients.
4. Expected OCR and AI chatbot outcomes.
5. Expected contribution of the project.
6. Measurable project success criteria.
7. Testing-based acceptance criteria.
8. Final project completion criteria.

Important instructions:

- Base all expected outcomes on the actual existing Medical Report AI implementation.
- Cover report upload, EasyOCR extraction, health parameter analysis, RAG chatbot, report history, report comparison and PDF generation.
- Do not invent accuracy percentages, performance benchmarks or guaranteed results.
- Distinguish expected outcomes from already verified results.
- Include practical ways to measure whether each outcome has been achieved.
- Clearly mention OCR limitations, missing reference ranges, Unknown classifications and possible AI-generated inaccuracies.
- Do not describe the application as a diagnostic or treatment system.
- Do not introduce future enhancements as current project outcomes.

Present the document in a professional format suitable for MCA final-year project documentation.

**answer:** # Stage 1: EasyOCR Implementation for Medical Report AI

**Project\:** Medical Report AI
**Implementation area\:** OCR – Optical Character Recognition
**Technology\:** Python, EasyOCR, Pillow, Streamlit

## 1\. Understanding the OCR module

In Medical Report AI, EasyOCR is responsible for converting text present in medical report images into machine-readable text.

For example, a laboratory report may visually contain\:

## Sample Blood Test Report

ILLUSTRATIVE SAMPLE — NOT A MEDICAL REFERENCE

| Test | Result | Unit | Reference Range |
|--------|--------|--------|--------|
| Hemoglobin | 13.5 | g/dL | 12.0–16.0 |
| WBC | 7,500 | cells/µL | 4,000–11,000 |
| RBC | 4.8 | million/µL | 4.2–5.9 |
| Platelets | 250,000 | cells/µL | 150,000–450,000 |
| Glucose | 160 | mg/dL | 70–140 |

Illustrative values and ranges only. Actual laboratory ranges vary.

A human can read this report directly, but a Python application needs the text to be extracted first.

The OCR workflow is\:

**Uploaded medical report image**

**Image reading and preparation**

**EasyOCR – readtext()**

**Bounding boxes + recognized text + confidence**

**Extracted and cleaned text**

**Next stage: Parameter extraction**

**Important\:** OCR only recognizes text. It does not understand whether Hemoglobin is high or low, and it does not perform medical analysis. That happens in later processing stages.

All code below is illustrative implementation code. It is not claimed to be copied from, tested against, or verified in your actual project.

---

# 2\. Importing and Initializing EasyOCR

## 2.1 Installing EasyOCR

If EasyOCR is already installed in your project environment, you do not need to install it again.

Otherwise, from your activated Python virtual environment\:

```bash
pip install easyocr
```



Pillow is useful for image handling\:

```bash
pip install pillow
```



## 2.2 Importing the library

```python
import easyocr
```



This imports the EasyOCR package into your Python program.

You can then use its `Reader` class to initialize OCR.

## 2.3 Initializing the OCR reader

```python
import easyocr

reader = easyocr.Reader(["en"])
```



Let's understand this\:

- `easyocr.Reader()` creates an OCR reader.
- `["en"]` specifies English as the recognition language.
- `reader` stores the initialized OCR object.

Why English?

Medical reports commonly use English names for parameters such as Hemoglobin, Platelets, Glucose and Creatinine. Your reader must be configured for the languages present in the documents you want to process.

### What happens during initialization?

EasyOCR loads the recognition models and their required resources.

Depending on the installation and configuration, model files may need to be downloaded the first time.

The reader can use an available GPU or CPU.

For a CPU-only configuration\:

```python
reader = easyocr.Reader(
    ["en"],
    gpu=False
)
```



For Medical Report AI, CPU mode can be useful when GPU support is unavailable.

---

# 3\. Creating and Reusing an OCR Reader

One important implementation decision is that you should not initialize EasyOCR repeatedly for every uploaded image.

Consider this approach\:

```python
def extract_text(image_path):

    reader = easyocr.Reader(["en"])

    results = reader.readtext(image_path)

    return results
```



The problem is that every function call creates a new reader and may reload model resources.

A better approach is to initialize the reader once and reuse it.

## 3.1 Reusable reader function

```python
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
```



### Explanation

1. Initially, `reader` is `None`\.
2. When `get_ocr_reader()` is called, Python checks whether a reader exists.
3. If not, it initializes EasyOCR.
4. It returns the reader.
5. Subsequent calls reuse the existing reader.

The `global` keyword allows the function to update the module-level variable.

This is one possible Python implementation pattern.

## 3.2 Reusing the reader in Streamlit

Streamlit provides `st.cache_resource`, which is useful for caching reusable resources such as OCR readers.

```python
import streamlit as st
import easyocr

@st.cache_resource
def load_ocr_reader():

    return easyocr.Reader(
        ["en"],
        gpu=False
    )
```



Calling it\:

```python
reader = load_ocr_reader()
```



**Why use `st.cache_resource`?**

Streamlit reruns application code when users interact with widgets. Without reuse, model initialization could happen repeatedly.

Caching the reader helps avoid unnecessary reinitialization.

For a shared application, verify that the cached reader is safe to reuse across sessions and that its resource usage is appropriate.

**Recommendation\:** For a Streamlit application, the cached-reader approach is a convenient pattern. Avoid creating a new EasyOCR reader inside every report-processing function.

---

# 4\. Reading an Uploaded Medical Report Image

Before sending an image to EasyOCR, Python needs to read the uploaded file.

There are two common ways to do this\:

1. Read an image from a file path.
2. Read an image directly from Streamlit's uploaded file object.

## 4.1 Reading an image using Pillow

Pillow is a Python library for opening and processing images.

```python
from PIL import Image

image = Image.open("blood_report.png")

print(image.size)
print(image.mode)
```



Explanation\:

- `Image.open()` opens the image.
- `image.size` returns its width and height.
- `image.mode` tells us its colour mode, such as RGB or grayscale.

For OCR, we can convert the image into RGB\:

```python
image = image.convert("RGB")
```



This helps standardize the image representation before processing.

## 4.2 Reading an uploaded image in Streamlit

A Streamlit uploaded file is not automatically a normal image path. It is an uploaded file object.

We can read it using `BytesIO`\:

```python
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
```



### Explanation

**Step 1**

```python
uploaded_file.getvalue()
```



Reads the uploaded file content as bytes.

**Step 2**

```python
BytesIO(...)
```



Creates an in-memory file-like object from those bytes.

**Step 3**

```python
Image.open(...)
```



Pillow opens the image from that in-memory object.

**Step 4**

```python
image.convert("RGB")
```



Converts it into a consistent colour representation.

**Step 5**

```python
st.image(image)
```



Displays the uploaded image in the Streamlit interface.

This approach avoids needing to save the image to disk just to read it.

## 4.3 Converting a Pillow image into a NumPy array

EasyOCR can receive an image as a NumPy array.

```python
import numpy as np

image_array = np.array(image)
```



Now `image_array` contains the image's pixel data.

This is useful because EasyOCR can process NumPy image arrays directly.

---

# 5\. Passing an Image to EasyOCR Using `readtext()`

The main EasyOCR function is\:

```python
reader.readtext()
```



Example\:

```python
import easyocr

reader = easyocr.Reader(["en"], gpu=False)

results = reader.readtext("blood_report.png")
```



Here\:

- `reader` is the initialized OCR reader.
- `"blood_report.png"` is the image path.
- `readtext()` performs text recognition.
- `results` contains the detected text information.

We can also pass a NumPy array\:

```python
results = reader.readtext(image_array)
```



For a Streamlit-uploaded image, this avoids saving it to a temporary file.

## 5.1 Useful `readtext()` arguments

```python
results = reader.readtext(
    image_array,
    detail=1,
    paragraph=False
)
```



| Argument | Purpose |
|--------|--------|
| `image_array` | Input image |
| `detail=1` | Returns bounding boxes, text and confidence |
| `paragraph=False` | Keeps detected text regions as separate results |

For medical reports, `paragraph=False` is useful because individual text regions can be reviewed separately.

If `detail=0` is used, EasyOCR returns recognized text strings without the full bounding-box and confidence information.

**Recommendation\:** Use `detail=1` while developing and evaluating your OCR module so you can inspect confidence scores and detected regions.

---

# 6\. Understanding EasyOCR Output

This is one of the most important parts of the OCR implementation.

EasyOCR generally returns each detection in the following structure\:

```python
[
    bounding_box,
    recognized_text,
    confidence_score
]
```



For example, an illustrative OCR result could look like this\:

```python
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
```



These are illustrative values, not output from an actual OCR execution.

Let's understand each part.

## 6.1 Bounding Boxes

A bounding box represents the location of recognized text within the image.

For example\:

```python
[
    [100, 50],
    [300, 50],
    [300, 80],
    [100, 80]
]
```



It represents four corner coordinates around a detected text region.

### Conceptual bounding box

```svg
<svg viewBox="0 0 340 145" width="100%" xmlns="http://www.w3.org/2000/svg"><rect x="8" y="8" width="324" height="129" rx="8" fill="#94a3b8" opacity="0.08" /><path d="M54 40 L280 40 L280 91 L54 91 Z" fill="#16a34a" fill-opacity="0.09" stroke="#16a34a" stroke-width="2" /><circle cx="54" cy="40" r="3" fill="#16a34a" /><circle cx="280" cy="40" r="3" fill="#16a34a" /><circle cx="280" cy="91" r="3" fill="#16a34a" /><circle cx="54" cy="91" r="3" fill="#16a34a" /><text x="65" y="72" font-size="17" fill="currentColor">Hemoglobin</text><text x="54" y="28" font-size="10" fill="#16a34a">Top-left</text><text x="280" y="108" text-anchor="middle" font-size="10" fill="#16a34a">Bottom-right</text></svg>
```

Illustration of a text region enclosed by a quadrilateral bounding box.

Why is this useful?

- It tells us where the text was found.
- It helps identify the position of a parameter name or value.
- It can help investigate reading-order and table-layout problems.
- It can support visual debugging of OCR results.

A medical report often uses columns, so spatial information can be important when later trying to associate a parameter with its value and reference range.

## 6.2 Recognized Text

This is the actual text recognized by EasyOCR.

Example\:

```python
text = "Hemoglobin"
```



Or\:

```python
text = "13.5"
```



EasyOCR does not automatically know that `13.5` belongs to Hemoglobin. It only recognizes a text region.

Associating names, values, units and reference ranges belongs to a later parameter-extraction stage.

## 6.3 Confidence Score

The confidence score indicates how confident the OCR recognition model is about a detected text result.

For example\:

```python
0.98
```



This is a confidence score, not a guaranteed probability that the recognized medical value is correct.

Consider these illustrative detections\:

| Recognized text | Confidence |
|--------|--------|
| Hemoglobin | 0.98 |
| 13.5 | 0.96 |
| Platelets | 0.91 |
| 250,000 | 0.62 |
| Creatinine | 0.43 |

A lower confidence score indicates that the detection deserves closer review.

However, a high score does not guarantee correctness. For example, OCR might confidently recognize `8.0` when the original value is `3.0`\.

**For Medical Report AI\:** Confidence scores should be used as review signals, not as medical validation.

---

# 7\. Extracting Recognized Text from OCR Results

Once `readtext()` returns its results, we can extract the recognized text.

Recall the output structure\:

```python
[
    bounding_box,
    recognized_text,
    confidence_score
]
```



The recognized text is at index `1`\.

## 7.1 Basic extraction

```python
extracted_text = []

for result in results:

    text = result[1]

    extracted_text.append(text)
```



Now `extracted_text` contains the recognized text strings.

Example\:

```python
[
    "Hemoglobin",
    "13.5",
    "WBC",
    "7500",
    "Platelets",
    "250000"
]
```



### Why use a loop?

EasyOCR can return many detected regions.

The loop processes each result and extracts its recognized text.

## 7.2 Using a list comprehension

The same operation can be written more compactly\:

```python
extracted_text = [
    result[1]
    for result in results
]
```



Both approaches achieve the same basic purpose.

For learning and debugging, the regular `for` loop is often easier to understand.

---

# 8\. Combining Extracted Lines into Readable Text

After extraction, the text is stored as individual strings in a list.

For further processing, we often need to combine them into one readable string.

## 8.1 Using `join()`

```python
readable_text = "\n".join(extracted_text)

print(readable_text)
```



Illustrative output\:

```plaintext
Hemoglobin
13.5
WBC
7500
Platelets
250000
```



### What does `"\n"` mean?

`\n` represents a newline character.

It places each detected text item on a separate line.

We can also use a space\:

```python
readable_text = " ".join(extracted_text)
```



Output\:

```plaintext
Hemoglobin 13.5 WBC 7500 Platelets 250000
```



### Which is better for medical reports?

For an initial OCR text representation, newline separation is generally easier to inspect.

It preserves the fact that separate text regions were detected.

However, it does not guarantee that the original table structure has been reconstructed correctly.

For example, EasyOCR may recognize a report's parameter name and numerical value as separate detections. The next processing stage will need to associate them correctly.

---

# 9\. Reviewing Low-Confidence OCR Results

This is particularly important for medical documents because a small recognition error can change the meaning of a numerical result.

For example\:

- `13.5` might be recognized as `I3.5`\.
- `250000` might be recognized as `25000`\.
- `3.0` might be recognized as `8.0`\.
- `mg/dL` might be recognized incorrectly.

We should not silently discard low-confidence detections.

## 9.1 Setting a review threshold

For demonstration, let's use\:

```python
CONFIDENCE_THRESHOLD = 0.50
```



This is an illustrative review threshold. It is not an established accuracy measure or a medically validated cutoff.

## 9.2 Flagging low-confidence results

```python
CONFIDENCE_THRESHOLD = 0.50

for result in results:

    bounding_box = result[0]
    text = result[1]
    confidence = result[2]

    if confidence < CONFIDENCE_THRESHOLD:

        print("Needs review:", text)

    else:

        print("Recognized:", text)
```



The problem with this example is that it only prints a review message. We also want to preserve every detection.

A better approach\:

```python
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
```



Example of the resulting structure\:

```python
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
```



The example omits the bounding-box coordinates for readability; the function retains them.

## 9.3 Why flag instead of deleting?

Suppose OCR recognizes a platelet value with a confidence score of `0.42`\.

If we delete the detection, we may lose an important medical value.

If we preserve it and mark it for review\:

- The original OCR result remains available.
- The application can display a warning.
- A user or reviewer can inspect the original image.
- Later processing can avoid treating the uncertain value as verified.

**Illustrative OCR review table**

| Detected text | Confidence | Review |
|--------|--------|--------|
| Hemoglobin | 0.98 | (No flag) |
| 13.5 | 0.96 | (No flag) |
| Platelets | 0.91 | (No flag) |
| 250000 | 0.42 | (Review) |

The confidence threshold shown is only an example. A high-confidence result can still be incorrect.

**Important design principle\:** A low-confidence OCR detection should not automatically become `Unknown` as a medical classification at this stage. OCR confidence and health parameter classification are different concepts. The next stage must decide whether the extracted information is sufficiently reliable for analysis.

---

# 10\. Cleaning Extracted OCR Text

OCR output can contain unnecessary spaces, blank lines and formatting inconsistencies.

For example, raw OCR text might look like this\:

```text
   MEDICAL LABORATORY REPORT

Hemoglobin     13.5   g/dL

WBC      7500 cells/uL

Platelets   250000
```

We can clean some formatting issues before sending the text to the next stage.

## 10.1 Importing the regular expression module

```python
import re
```



The `re` module supports pattern-based text processing.

## 10.2 Creating a text-cleaning function

```python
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
```



### Understanding the function

**Step 1: Split the text into lines**

```python
text.splitlines()
```



Creates a list containing separate lines.

**Step 2: Remove unnecessary spaces**

```python
line.strip()
```



Removes leading and trailing whitespace.

**Step 3: Remove empty lines**

```python
if line
```



Keeps only lines containing text.

**Step 4: Normalize repeated spaces**

```python
re.sub(r"[ \t]+", " ", line)
```



Replaces repeated spaces or tabs with one space.

**Step 5: Join the lines**

```python
"\n".join(cleaned_lines)
```



Combines the cleaned lines.

## 10.3 Before and after cleaning

**Before cleaning**

```text
   MEDICAL LABORATORY REPORT

Hemoglobin     13.5   g/dL

WBC      7500 cells/uL
```

---

**After cleaning**

```plaintext
MEDICAL LABORATORY REPORT
Hemoglobin 13.5 g/dL
WBC 7500 cells/uL
```



## 10.4 What should we avoid removing?

Medical report text contains punctuation that can be meaningful.

For example\:

- `13.5` — decimal point.
- `250,000` — comma in a numerical value.
- `mg/dL` — slash in a unit.
- `12-16` — range separator.
- `HbA1c` — mixed letters and numbers.

Avoid aggressive cleaning such as\:

```python
# Do not use this as a general medical OCR cleaner
cleaned_text = re.sub(r"[^a-zA-Z0-9 ]", "", text)
```



This would remove decimal points, commas, slashes and hyphens. It could damage important medical information.

**Recommendation\:** Keep both the raw OCR output and cleaned OCR text. Cleaning should normalize formatting, not change the underlying recognized values.

---

# 11\. Complete Practical EasyOCR Implementation

Now let's combine the main concepts into one small Streamlit application.

This example includes\:

1. Image uploading.
2. Image validation.
3. EasyOCR reader initialization and reuse.
4. OCR execution using `readtext()`\.
5. Bounding boxes and confidence scores.
6. Text extraction.
7. Low-confidence review flags.
8. Text cleaning.
9. Displaying the results.

(Illustrative complete example)

## 11.1 Complete code

Create a demonstration file named `ocr_demo.py`\:

```python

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
```

## 11.2 How the complete implementation works

| Step | Function | Responsibility |
|--------|--------|--------|
| 1 | `load_ocr_reader()` | Initializes and reuses EasyOCR. |
| 2 | `clean_ocr_text()` | Normalizes extracted text. |
| 3 | `extract_text_from_image()` | Executes OCR and organizes detections. |
| 4 | `st.file_uploader()` | Receives the uploaded image. |
| 5 | `Image.open()` | Reads the image using Pillow. |
| 6 | `reader.readtext()` | Recognizes text from the image. |
| 7 | `st.dataframe()` | Displays OCR detections and confidence. |
| 8 | `st.text_area()` | Displays cleaned extracted text. |

To run the demonstration\:

```bash
streamlit run ocr_demo.py
```



**Scope note\:** This demonstration accepts image files only. It does not implement PDF page conversion or claim support for every file type supported by your existing project. It also does not implement parameter identification.

## 11.3 How OCR output moves to the next stage

The OCR function returns a dictionary\:

```python
output = {
    "raw_text": raw_text,
    "cleaned_text": cleaned_text,
    "detections": detections
}
```



The most important output for subsequent text processing is\:

```python
cleaned_text = output["cleaned_text"]
```



For example, it may contain\:

```plaintext
MEDICAL LABORATORY REPORT
Hemoglobin 13.5 g/dL
WBC 7500 cells/uL
Platelets 250000 cells/uL
Glucose 160 mg/dL
```



The next parameter-extraction module can receive this string as input.

The detection list should also be retained because it contains confidence scores and bounding-box information that may help review uncertain OCR results.

**OCR module output**

(Ready for next processing stage)

- `raw_text`\: Original recognized text.
- `cleaned_text`\: Normalized text.
- `detections`\: Individual text regions, confidence scores and bounding boxes.
- `review_required`\: Flags for low-confidence detections.
  
  ---
  
  **Next module input**

The cleaned OCR text, together with its review information, can be supplied to the parameter-extraction stage.

---

# 12\. Important Points to Remember

Before considering the EasyOCR implementation complete, remember these engineering principles\:

1. Initialize the OCR reader once and reuse it.
2. Use `readtext()` with detailed output when confidence and bounding-box inspection are needed.
3. Preserve the original OCR output.
4. Do not silently discard low-confidence detections.
5. Keep numerical punctuation and measurement units during text cleaning.
6. Treat OCR confidence as a review signal, not proof of correctness.
7. Do not classify medical parameters inside the OCR module.
8. Keep OCR processing separate from parameter extraction.
9. Handle invalid images and OCR failures appropriately.
10. Verify extracted values against the original report during testing.

## Stage 1 completion

(EasyOCR implementation walkthrough completed)

We have covered all ten requested EasyOCR topics, including an integrated Streamlit example.

**We will stop here.** The next stage will be parameter extraction: identifying medical parameter names, numerical values, units and reference ranges from the OCR text, including handling variations such as `Hb`, `Hemoglobin` and different report layouts.
