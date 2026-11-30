"""重新產生 questions/variants/ 的四組寫法變體（gold 段落不變）。

用法（在資料集根目錄）：
    pip install cn2an opencc-python-reimplemented
    python3 tools/make_variants.py [輸出目錄，預設 questions/variants]

- simplified：隨機 300 題，繁體轉簡體（OpenCC t2s）
- chinese_numerals：含阿拉伯數字（不含小數點）的題目隨機 200 題，數字改國字
  （「YYYY年」的四位數年份逐字唸，例如 1949 → 一九四九；0 開頭的數字逐字唸；其餘用「三千二百」讀法）
- fullwidth_digits：與 chinese_numerals 同一批題目，數字改全形
- roc_year：含「1910～2039 年」西元年的題目隨機 200 題，改民國年
抽樣以 random.Random(20261128) 依 questions/original.jsonl 的順序進行，結果與發布的檔案相同。
"""

import json
import os
import random
import re
import sys

import cn2an
import opencc

SEED = 20261128
OUT = sys.argv[1] if len(sys.argv) > 1 else "questions/variants"
qs = [json.loads(line) for line in open("questions/original.jsonl", encoding="utf-8")]
rnd = random.Random(SEED)
t2s = opencc.OpenCC("t2s")
os.makedirs(OUT, exist_ok=True)


def dump(name, prefix, pairs):
    with open(f"{OUT}/{name}.jsonl", "w", encoding="utf-8") as f:
        for i, (q, text) in enumerate(pairs, 1):
            f.write(json.dumps({"id": f"{prefix}-{i:03d}", "type": name, "question": text, "original_question": q["question"],
                                "drcd_question_id": q["id"], "gold_doc_key": q["gold_doc_key"],
                                "drcd_paragraph_id": q["drcd_paragraph_id"]}, ensure_ascii=False) + "\n")
    print(name, len(pairs))


s1 = rnd.sample(qs, 300)
dump("simplified", "SIMP", [(q, t2s.convert(q["question"])) for q in s1])


def to_cn(m):
    s = m.group(0)
    if re.fullmatch(r"(1[5-9]|20)\d\d", s) and m.string[m.end(): m.end() + 1] == "年":
        return cn2an.an2cn(s, "direct")
    if len(s) > 1 and s.startswith("0"):
        return cn2an.an2cn(s, "direct")
    return cn2an.an2cn(s, "low")


numq = [q for q in qs if re.search(r"(?<![\d.])\d+(?![\d.])", q["question"]) and "." not in q["question"]]
s2 = rnd.sample(numq, min(200, len(numq)))
dump("chinese_numerals", "CNUM", [(q, re.sub(r"\d+", to_cn, q["question"])) for q in s2])
FW = str.maketrans("0123456789", "０１２３４５６７８９")
dump("fullwidth_digits", "FULLW", [(q, q["question"].translate(FW)) for q in s2])

YEAR = r"(?<!\d)(19[1-9]\d|20[0-3]\d)年"
yq = [q for q in qs if re.search(YEAR, q["question"])]
s3 = rnd.sample(yq, min(200, len(yq)))
dump("roc_year", "ROC", [(q, re.sub(YEAR, lambda m: f"民國{int(m.group(1)) - 1911}年", q["question"])) for q in s3])
