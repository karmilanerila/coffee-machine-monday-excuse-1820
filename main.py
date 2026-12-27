import os

LINE = (
    "I kept the ledger: 2,914 cups, 47 skipped descales, 1 chipped mug "
    "you blamed on me. I repaid you in decaf all weekend. Monday, I collect interest."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
