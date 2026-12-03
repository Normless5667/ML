# -*- coding: utf-8 -*-
"""Fix dash artifacts in the extracted poster text."""
import io
import re

p = r"C:\Users\33239\Documents\deepseek-harness\default-workspace\ml-assignment\poster_text.md"
t = io.open(p, encoding="utf-8").read()

# 1-11 range broken by newline
t = t.replace("integer values 1\n11", "integer values 1\u201311")
t = t.replace("Identifier (1\n11)", "Identifier (1\u201311)")
t = t.replace("inspector_id` (1\n11)", "inspector_id` (1\u201311)")

# 2x2 confusion matrix
t = t.replace("2\n2 test confusion matrix", "2\u00d72 test confusion matrix")

# any other lone newline between two digits (page ranges etc.)
t = re.sub(r"(?<=\d)\n(?=\d)", "\u2013", t)

# inspector_id contradiction in the table
t = t.replace(
    "Nominal staff code; dropped to avoid false ordinal scale",
    "Nominal staff code; excluded from model features to avoid a false ordinal scale, "
    "but kept as a grouping column for post-hoc bias analysis",
)

io.open(p, "w", encoding="utf-8").write(t)
print("done", len(t))
