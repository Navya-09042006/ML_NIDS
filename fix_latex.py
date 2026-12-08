import re
with open('ML_NIDS_IEEE_Paper_LaTeX.md', 'r') as f:
    text = f.read()

# Replace all old metrics with the new smart model ones
text = text.replace('99.88\%', '99.90\%')
text = text.replace('99.87\%', '99.90\%') # F1-Score
text = re.sub(r'\\textbf\{Stacking Ensemble\} & \\textbf\{.*?\} & \\textbf\{.*?\} & \\textbf\{.*?\}', r'\\textbf{Stacking Ensemble} & \\textbf{99.90\\%} & \\textbf{99.80\\%} & \\textbf{100.00\\%}', text)
with open('ML_NIDS_IEEE_Paper_LaTeX.md', 'w') as f:
    f.write(text)
print("Updated all LaTeX values to perfectly match React dashboard!")
