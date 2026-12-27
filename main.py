import os
from pathlib import Path

ENTRY = "Lost Kit Ledger: bin photos, searchable claim list for parents; $12/mo, first list free.\nDay1 NUMBER. Nora: Rafael's Ashgrove boy lost blue name-tape raincoat in March; office: 3 weeks. Whole bin one Friday list, or own photo each? Shop: One Friday list, each own photo/line. First list free; tomorrow, its line. Nora: Each own line. Tomorrow.\nDay2 RADIATOR. Nora: Raincoat listed last night, found today; photos free—add grey coat+red scarf? Shop: 'Blue raincoat, name tape — Ashgrove Primary bin, March.' Not listed yet; not our find. Both join Friday, own photos; first list free, not each photo. Nora: First list free; I was wrong.\nDay3 REEL. Nora: Coat+scarf on Friday's list; boy checks raincoat nightly. Rafael Thursday—promise coat back Friday? Shop: Thursday, tell him: 'Friday's list carries his blue raincoat+name tape, own photo/line; I promise the listing, not its return.' None listed yet; all join Friday. Nora: Friday list kept its word; today refused the coat promise. I come back."

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
