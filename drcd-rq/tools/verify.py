"""檢查資料一致性（在資料集根目錄執行：python3 tools/verify.py）。

- 每題的 gold_doc_key 都在 corpus/paragraphs/，且 drcd_paragraph_id 與 corpus/mapping.csv 一致
- 變體題與別名題的 original_question 等於 DRCD 原題（questions/original.jsonl）
- 別名題：原名出現在原題與正確段落；別名在整個語料（1,000 段）都沒出現；題目＝原題把原名換成別名
"""
import csv
import json
import os
import sys

err = []
para = {f[:-4]: open(f"corpus/paragraphs/{f}", encoding="utf-8").read() for f in os.listdir("corpus/paragraphs")}
mp = {r["doc_key"]: r["drcd_paragraph_id"] for r in csv.DictReader(open("corpus/mapping.csv", encoding="utf-8-sig"))}
corpus = "\n".join(para.values())


def rows(p):
    return [json.loads(line) for line in open(p, encoding="utf-8")]


orig = {q["id"]: q for q in rows("questions/original.jsonl")}


def check_gold(q, name):
    if q["gold_doc_key"] not in para:
        err.append(f"{name} {q['id']}：gold_doc_key 不在語料")
    elif mp[q["gold_doc_key"]] != q["drcd_paragraph_id"]:
        err.append(f"{name} {q['id']}：drcd_paragraph_id 與 mapping 不符")


for q in orig.values():
    check_gold(q, "original")
for f in sorted(os.listdir("questions/variants")):
    for q in rows(f"questions/variants/{f}"):
        check_gold(q, f)
        if orig[q["drcd_question_id"]]["question"] != q["original_question"]:
            err.append(f"{f} {q['id']}：original_question 與 DRCD 原題不符")
for q in rows("questions/alias.jsonl"):
    check_gold(q, "alias")
    if orig[q["drcd_question_id"]]["question"] != q["original_question"]:
        err.append(f"alias {q['id']}：original_question 與 DRCD 原題不符")
    if q["term"] not in q["original_question"] or q["term"] not in para[q["gold_doc_key"]]:
        err.append(f"alias {q['id']}：原名「{q['term']}」不在原題或正確段落")
    if q["alias"] in corpus:
        err.append(f"alias {q['id']}：別名「{q['alias']}」出現在語料中")
    if q["original_question"].replace(q["term"], q["alias"]) != q["question"]:
        err.append(f"alias {q['id']}：題目不是原題把原名換成別名")
n = len(rows("questions/unanswerable.jsonl"))
print(f"段落 {len(para)}、原題 {len(orig)}、查無題 {n}；問題 {len(err)} 項")
for e in err:
    print(" -", e)
sys.exit(1 if err else 0)
