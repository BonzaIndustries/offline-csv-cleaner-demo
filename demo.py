import hashlib
import re
from datetime import datetime

DATE_FORMATS = ("%d/%m/%Y", "%d-%m-%Y", "%Y/%m/%d", "%Y-%m-%d")

SAMPLE_ROWS = [
    ["16/12/2026", " Studio Alfa SRL ", "1.250,50"],
    ["17-12-2026", "Beta SNC", "90,00"],
    ["2026/12/16", "Studio Alfa SRL", "1.250,50"],
    ["18/12/2026", "Gamma SRL", "340,00"],
]

def normalize_cell(value: str) -> str:
    text = re.sub(r"\s+", " ", (value or "").strip())
    if not text:
        return ""
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    if re.match(r"^-?\d{1,3}(\.\d{3})*,\d{1,2}$", text):
        return text.replace(".", "").replace(",", ".")
    return text

def row_hash(row: list[str]) -> str:
    return hashlib.sha256("|".join(c.lower() for c in row).encode("utf-8")).hexdigest()

def main() -> None:
    seen: set[str] = set()
    clean: list[list[str]] = []
    skipped = 0
    for row in SAMPLE_ROWS:
        norm = [normalize_cell(c) for c in row]
        h = row_hash(norm)
        if h in seen:
            skipped += 1
            continue
        seen.add(h)
        clean.append(norm)
    print(f"[DEMO ONLY] Clean rows: {len(clean)} | Duplicates skipped: {skipped}")
    for r in clean:
        print(" ", r)
if __name__ == "__main__":
    main()
