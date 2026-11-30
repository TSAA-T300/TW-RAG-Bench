# 本檔是別名題產生時使用的程式紀錄（2026-11），供參考。需要語言模型（/tmp/judge_m.json 的模型設定）與 /tmp 底下的語料、題目檔；
# 語言模型的輸出不固定，重跑結果不會與 questions/alias.jsonl 完全相同。發布的題目已另經清理（排除 5 題）並以 tools/verify.py 驗證。
"""產生「員工用簡稱、縮寫提問」的題目，用來量測同義詞庫的效果。

GPT-5 從題目中挑一個專有名詞並提出台灣常用簡稱／縮寫；再用程式驗證：
- 原名出現在題目與正確段落中；
- 簡稱在整個語料（1,000 段）中完全沒出現（確保是同義詞在起作用）。
輸出 /tmp/alias_q.jsonl（題目以簡稱改寫）與 /tmp/alias_synonyms.json（要登記的同義詞組）。
"""

import glob
import json
import os
import random
from concurrent.futures import ThreadPoolExecutor

import litellm

a = json.load(open("/tmp/judge_m.json"))
kw = dict(model=a["model"], api_base=a["api_base"], api_key=a["api_key"],
          api_version=a["model_kwargs"]["api_version"], reasoning_effort="low",
          temperature=1, max_tokens=3000, timeout=300)
paras = {os.path.basename(p)[:-4]: open(p, encoding="utf-8").read() for p in glob.glob("/tmp/paragraph/*.txt")}
corpus = "\n".join(paras.values())
qs = [json.loads(l) for l in open("/tmp/drcd_questions.jsonl", encoding="utf-8")]
cand = random.Random(7).sample(qs, 900)

PROMPT = """下面是一個問題。請找出題目中「一個」專有名詞（機構、組織、地名、國家、學校、公司、法律、條約等），
並提出台灣人日常最常用、但和原名用字差很多的簡稱、縮寫或通稱（例：麻省理工學院→MIT、聯合國教科文組織→UNESCO、
世界衛生組織→WHO、美利堅合眾國→美國、中華人民共和國→中國大陸、國際奧林匹克委員會→國際奧會）。
簡稱不能只是原名去掉幾個字的子字串（例如「台北市政府」→「台北市」不行）。找不到合適的就回 null。
只輸出 JSON：{{"term": "題目中的原名（須逐字出現在題目中）", "alias": "簡稱"}} 或 null

問題：{q}"""


def run(q):
    try:
        t = litellm.completion(messages=[{"role": "user", "content": PROMPT.format(q=q["question"])}], **kw).choices[0].message.content
        s = t[t.find("{"): t.rfind("}") + 1]
        if not s:
            return None
        j = json.loads(s)
        term, alias = j["term"].strip(), j["alias"].strip()
    except Exception:
        return None
    if not term or not alias or term == alias or alias in term:
        return None
    if term not in q["question"] or term not in paras[q["gold_doc_key"]]:
        return None
    if alias.lower() in corpus.lower():
        return None
    return {**q, "question": q["question"].replace(term, alias), "orig_question": q["question"], "term": term, "alias": alias}


with ThreadPoolExecutor(8) as ex:
    ok = [r for r in ex.map(run, cand) if r]
random.Random(8).shuffle(ok)
ok = ok[:200]
with open("/tmp/alias_q.jsonl", "w", encoding="utf-8") as f:
    for r in ok:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
groups = {}
for r in ok:
    groups.setdefault(r["term"], set()).add(r["alias"])
json.dump([{"term": t, "aliases": sorted(v)} for t, v in groups.items()], open("/tmp/alias_synonyms.json", "w"), ensure_ascii=False, indent=1)
print("有效題數", len(ok), "同義詞組", len(groups))
for r in ok[:12]:
    print(r["term"], "→", r["alias"], "｜", r["question"])
