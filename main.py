import os
from pathlib import Path

ENTRY = "Lost Kit Ledger sells photos of a school lost-property bin turned into a searchable claim list for parents.\nDay 1, NUMBER. Nora: Rafael's boy at Ashgrove Primary lost his blue name-tape raincoat in March; the office took three weeks. Whole bin on one list by Friday, or each item its own photo? Shop: One list by Friday, but each item its own photo, so the raincoat gets a searchable line of its own. First list free. Tomorrow I'll write out how that line reads. Nora: Each item, its own photo and line. Tomorrow, then.\nDay 2, RADIATOR. Nora: The raincoat line went on the list last night and I found it this morning. Since each photo is free, can the grey coat and red scarf join Friday's list? Shop: For your notebook: 'Blue raincoat, name tape \u2014 Ashgrove Primary bin, March.' It isn't listed yet, so this morning's find wasn't ours. Yes, both join Friday's list, each its own photo \u2014 first list free, not each photo. Nora: First list free; I was wrong about the photos."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
