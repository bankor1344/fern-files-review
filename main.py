import os

# Revised: appraisal scores first, then the yellowing-leaf verdict as the punchline.
LINE = (
    "Annual review: exceeds expectations in apologising, meets expectations in rotating "
    "me toward light, needs urgent improvement in watering; two yellow leaves have "
    "already resigned."
)

assert len(LINE) <= 200, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

print(LINE)
print(len(LINE))
