"""核對每題的引文（evidence.quote）是否逐字出現在出處文件的純文字版中（忽略空白）。
掃描檔題（type=scan）的引文來自影像判讀，查無題（type=unans）沒有出處，兩者略過。
附件表格題（type=table）的引文可能是同一列多個儲存格以「|」串接，逐格核對。

用法（在測試集根目錄執行）：python3 tools/verify_evidence.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
norm = lambda s: re.sub(r"\s+", "", s or "")
bad = checked = 0
for line in open(ROOT / "questions" / "questions.jsonl", encoding="utf-8"):
    q = json.loads(line)
    if q["type"] in ("scan", "unans"):
        continue
    for ev in q["evidence"]:
        text = norm((ROOT / "extracted_text" / (ev["file"] + ".txt")).read_text(encoding="utf-8"))
        parts = [ev["quote"]]
        if q["type"] == "table":
            parts = [p for p in re.split(r"\s*\|\s*|、|，|：", ev["quote"]) if len(norm(p)) >= 2]
        miss = [p for p in parts if norm(p) not in text]
        checked += 1
        if miss:
            bad += 1
            print(q["id"], ev["file"], "找不到：", miss[:3])
print(f"核對 {checked} 段引文，不符 {bad} 段")
