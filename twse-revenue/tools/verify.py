"""逐題重跑 pandas_code，檢查結果與標準答案一致（在 twse-revenue/ 目錄執行）。

    pip install pandas openpyxl
    python3 tools/verify.py
"""
import json
import sys

err = []
qs = [json.loads(line) for line in open("questions/questions.jsonl", encoding="utf-8")]
for q in qs:
    ns = {}
    exec(q["pandas_code"], ns)
    r = ns["result"]
    v = q["answer_value"]
    if v is None:
        # 排名列舉題：結果為名稱清單，與答案字串比對
        got = "、".join(r) if isinstance(r, (list, tuple)) else str(r)
        ok = got == q["answer"]
    else:
        num = r[1] if isinstance(r, (list, tuple)) else r
        ok = abs(float(num) - float(v)) <= max(0.5, abs(float(v)) * 1e-9) if isinstance(v, int) else round(float(num), 2) == v
    if not ok:
        err.append(f"{q['id']}：計算結果 {r} ≠ 標準答案 {q['answer']}")
print(f"題目 {len(qs)} 題；不一致 {len(err)} 題")
for e in err:
    print(" -", e)
sys.exit(1 if err else 0)
