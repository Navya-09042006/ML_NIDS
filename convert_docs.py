import pypandoc
import os

print("Converting Review_1.md to docx...")
pypandoc.convert_file('Review_1.md', 'docx', outputfile='Review_1.docx')

print("Converting ML_NIDS_Enhanced_Project_Report.md to docx...")
pypandoc.convert_file('ML_NIDS_Enhanced_Project_Report.md', 'docx', outputfile='ML_NIDS_Enhanced_Project_Report.docx')

print("Converting Review_1_Viva_Preparation.md to docx...")
pypandoc.convert_file('Review_1_Viva_Preparation.md', 'docx', outputfile='Review_1_Viva_Preparation.docx')

print("Success! DOCX files generated.")
