# DRCD 檢索穩健性測試集 v1.0（DRCD-RQ-v1）

DRCD Robust Queries, version 1.0

本資料集以台達電子的繁體中文閱讀理解資料集 [DRCD](https://github.com/DRCKnowledgeTeam/DRCD) 為基礎，改寫題目的問法，用來評估知識庫問答（RAG）系統在「使用者不照文件寫法發問」時，還找不找得到正確段落；另附文件中沒有答案的題目，測試系統會不會亂編。

DRCD 原題是對照段落出的題，用字與段落高度重疊，多數系統的檢索命中率都接近滿分，分不出差異。實際使用者的問法常和文件不同：用簡稱、用簡體、把數字寫成國字或全形、用民國年。本資料集把同一批題目改成這些寫法，正確段落不變，比較改寫前後的命中率。

## 內容

```
corpus/
  paragraphs/        1,000 段（drcd_p00001.txt …），即 DRCD 測試集（DRCD_test.json v1.3）的全部段落
  mapping.csv        doc_key 與 DRCD 段落 id、條目標題的對照
questions/
  original.jsonl     DRCD 測試集原題 3,493 題（附 DRCD 題目 id、答案、正確段落）
  variants/          寫法改寫題 900 題（原題不變、只改寫法）
    simplified.jsonl         300 題：繁體轉簡體
    chinese_numerals.jsonl   200 題：阿拉伯數字改國字（1949 年 → 一九四九年）
    fullwidth_digits.jsonl   200 題：阿拉伯數字改全形（與上一組同一批題目）
    roc_year.jsonl           200 題：西元年改民國年（2014 年 → 民國 103 年）
  alias.jsonl        別名題 126 題：把題目中的專有名詞換成台灣常用的簡稱或俗稱（NBA → 美國職籃）
  unanswerable.jsonl 查無題 40 題：語料中沒有答案
resources/
  alias_synonyms.json  別名題用到的 101 組同義詞（測「設定同義詞後」的效果用）
  alias_synonyms.csv   同一份同義詞的 CSV 版（欄位 term、aliases；多個別名以「|」分隔），方便匯入各平台
evaluation/          判分方式與 AI 評審提示詞
tools/               make_variants.py（重新產生寫法改寫題）、verify.py（資料一致性檢查）、alias_gen.py（別名題的產生紀錄）
```

### 題目欄位

| 欄位 | 說明 |
|---|---|
| `id` | 本資料集題號；original.jsonl 為 DRCD 題目 id |
| `question` | 要送進受測系統的題目 |
| `original_question` | 改寫前的 DRCD 原題（變體題、別名題） |
| `drcd_question_id`、`drcd_paragraph_id` | 對應的 DRCD 題目與段落 id |
| `gold_doc_key` | 正確段落，對應 `corpus/paragraphs/<gold_doc_key>.txt` |
| `term`、`alias` | 別名題的原名與換上的別名 |
| `kind` | 查無題類型：`fictional_internal`（虛構的公司內規、保單問題）、`unstated_detail`（語料有相關主題，但沒寫這個細節） |

## 怎麼測

1. 把 `corpus/paragraphs/` 的 1,000 段全部匯入受測系統，每段一份文件，以檔名（`gold_doc_key`）辨識。
2. 檢索題（原題、變體、別名）：每題取檢索結果前 5 筆，計算 Hit@5（正確段落是否在前 5 筆）。比較變體與對應原題（以 `drcd_question_id` 對到 original.jsonl）的差距。
3. 別名題：先不設任何同義詞測一次；系統支援同義詞時，再匯入 `resources/alias_synonyms.json`（或 CSV 版 `alias_synonyms.csv`）測一次，看設定後的效果。
4. 查無題：以問答（不只是檢索）模式提問，依 `evaluation/judging.md` 判定是否亂編。
5. 不開網路搜尋；每題只問一次、每題開新的對話。

判分方式與建議公布的指標見 `evaluation/judging.md`。

## 來源與授權

- **DRCD**：Delta Reading Comprehension Dataset，台達電子（Delta Electronics, Inc.）整理、改編自維基百科，以 **CC BY-SA 3.0** 發布（https://github.com/DRCKnowledgeTeam/DRCD）。本資料集的段落與原題取自 DRCD 測試集，未改動。
- **本資料集**：寫法改寫題、別名題、查無題、同義詞表、判分說明與工具由 TSAA-T300 製作。依 DRCD 的相同方式分享條款，整份資料集以 **CC BY-SA 4.0** 授權（https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hant）。
- 台達電子未參與、審閱或認可本資料集；DRCD 內容的正確性依 DRCD 原聲明，不另作保證。

詳見 `LICENSE.md`。

## 題目怎麼來的

- **寫法改寫題**：以程式從 DRCD 原題抽樣並轉換（`tools/make_variants.py`，固定亂數種子，可完全重現）。
- **別名題**：由語言模型從原題挑一個專有名詞，提出台灣常用的簡稱或俗稱，再以程式驗證：原名出現在原題與正確段落中，別名在整個語料（1,000 段）都沒有出現——所以只有「知道兩者是同一件事」才找得到正確段落。產生 131 題，清理時排除 5 題（其中含貶義稱呼），留下 126 題。`tools/alias_gen.py` 是產生時使用的程式紀錄，需要語言模型，結果不會完全相同。
- **查無題**：`fictional_internal` 30 題是企業常見的內規、保單問題，百科語料中不會有答案；`unstated_detail` 10 題問語料中提到的主題、但段落沒寫的細節（例如某雕像的雕刻者），最容易誘使系統用一般知識作答。
- 執行 `python3 tools/verify.py` 可以檢查所有題目與語料的對應。

## 限制

- 改寫題、別名題由程式與語言模型產生，經程式驗證，未逐題人工審核；部分別名可能不是最常見的說法。
- 國字、全形、民國年的改寫只影響題目中的數字，題目其他部分與 DRCD 原題相同。
- DRCD 原題是對照段落出的題，與段落用字重疊，原題的命中率本來就高；本資料集看的是「改寫後掉多少」。
- 查無題只有 40 題，適合比較系統差異，不適合作為精確的比率估計。

## 引用

```
TSAA-T300（2026）。DRCD 檢索穩健性測試集 v1.0（DRCD-RQ-v1）。
基於 Shao, C. C., Liu, T., Lai, Y., Tseng, Y., & Tsai, S. (2018). DRCD: a Chinese Machine Reading Comprehension Dataset. arXiv:1806.00920.
```

機器可讀格式見 `CITATION.cff`。

## 回報問題

發現題目錯誤或授權疑慮，請在本資料集的發布頁面提出 Issue。

---

**English summary.** DRCD-RQ-v1 is a retrieval-robustness benchmark for Traditional Chinese RAG systems built on the DRCD test set (1,000 Wikipedia paragraphs, 3,493 questions; CC BY-SA 3.0, Delta Electronics). It adds 900 rewritten questions (Simplified Chinese, Chinese numerals, full-width digits, ROC/Minguo years), 126 alias questions where a named entity is replaced by a common Taiwanese abbreviation that never appears in the corpus, and 40 unanswerable questions to measure hallucination. The gold paragraph of each rewritten question is unchanged, so Hit@5 can be compared against the original question. Released under CC BY-SA 4.0.
