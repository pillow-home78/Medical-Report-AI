# import easyocr

# reader = easyocr.Reader(['en'])

# # result = reader.readtext('reports/sample_report.png')
# result = reader.readtext('ocr_service/reports/sample_report.png')
# for detection in result:
#     text = detection[1]
#     confidence = detection[2]
#     print(text, "->", confidence)

import easyocr

# EasyOCR reader
reader = easyocr.Reader(['en'])

# Medical report image read karo
result = reader.readtext('ocr_service/reports/sample_report.png')

# Extracted text ko store karne ke liye
extracted_text = []

for detection in result:
    text = detection[1]
    confidence = detection[2]

    print(text, "->", confidence)

    extracted_text.append(text)

# Saara extracted text ek file mein save karo
with open('ocr_service/extracted_text.txt', 'w', encoding='utf-8') as file:
    for text in extracted_text:
        file.write(text + '\n')

print("\nOCR completed successfully!")
print("Extracted text saved in extracted_text.txt")