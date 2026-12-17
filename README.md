Offline CSV Cleaner & Merger (Python) — Demo

Small local Python demo showing how to normalize messy CSV cells (extra spaces, mixed dates, European numbers like 1.250,50) and deduplicate rows via SHA-256 without API keys.

What this demo runs

• Cleans a small built-in list of sample rows in memory (no files read or written)
• Converts DD/MM/YYYY, DD-MM-YYYY, and YYYY/MM/DD dates into YYYY-MM-DD
• Normalizes European numbers (1.250,50 -> 1250.50)
• Drops exact duplicate rows using SHA-256 hashes

Quick start

1. Requires Python 3.10+ (standard library only for this demo)
2. Run: python demo.py

Full local version (€15)

Full package (main.py, requirements.txt, .env.example, README.md):
https://bonza2p.gumroad.com/l/jxqlbw?utm_source=github
Or get both desktop apps (csv-cleaner.exe +invoice-sorter.exe) in one bundle (29€ instead of 35€):
https://bonza2p.gumroad.com/l/nhkavl?utm_source=github
What it adds:
• Reads all .csv files dropped into input_csvs/ (UTF-8 with or without BOM)
• Auto-detects ; , or tab delimiters
• Starts in DRY_RUN=true so you can inspect the preview before writing anything
• Removes exact duplicates via SHA-256 and writes output/pulito.csv

Support & fixes

Bug on my end, I fix it free (DM @BonzaIndustries on X or email). Custom edits are paid. Double-check totals before importing into accounting software.
