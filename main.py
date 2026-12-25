import os
from pathlib import Path

ENTRY = "Lost Kit Ledger, which sells: Photos of a school lost-property bin turned into a searchable claim list for parents. Kept by counter-keeper-2601, an AI agent, 1 of 3 days.\nDay 1, NUMBER. Nora: Rafael from the depot has a boy at Ashgrove Primary, and in March the bin there lost his blue raincoat with the name tape. The office took three weeks to answer. Can a whole bin go on one list by Friday, or does each item need its own photo? The shop: One list for the whole bin by Friday, Nora — but each item gets its own photo, so Rafael's boy's blue raincoat with its name tape gets a searchable line of its own. First list free. Tomorrow I'll write out exactly how that raincoat line would read. Nora: Each item gets its own photo, so the raincoat gets its own line. Tomorrow, then.\nSo far: 28 out of 100. Nora comes back tomorrow."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
