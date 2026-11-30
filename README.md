# TW-RAG-Bench

繁體中文知識庫問答（RAG）系統的公開評測資料集。每個資料集附語料、題目、標準答案、判分方式與重現工具，讓不同系統可以用同一套規則比較。

| 資料集 | 測什麼 | 規模 | 授權 |
|---|---|---|---|
| [`drcd-rq/`](drcd-rq/) DRCD 檢索穩健性測試集 | 使用者不照文件寫法發問時，還找不找得到正確段落（簡體、國字數字、全形、民國年、別名）；文件沒有答案時會不會亂編 | 1,000 段百科；原題 3,493、改寫題 900、別名題 126、查無題 40 | CC BY-SA 4.0（基於 DRCD） |
| [`twse-revenue/`](twse-revenue/) 上市櫃營收 Excel 問答集 | 在近 2,000 列的試算表上做加總、篩選、排名、跨列計算 | 2 份 xlsx；40 題 | 資料：政府資料開放授權條款第 1 版；題目與工具：CC BY 4.0 |

## 怎麼選

- 想知道系統的**檢索在中文寫法差異下穩不穩**：用 `drcd-rq`，看改寫題相對原題掉多少 Hit@5。
- 想知道系統**能不能讀整張表、做計算**：用 `twse-revenue`。只檢索片段的系統通常只答得出單格查詢。
- 想知道系統**查不到時會不會亂編**：用 `drcd-rq` 的查無題。

各資料集的評測條件、判分規則與建議公布的指標，見各自的 `evaluation/judging.md`。

## 共同原則

- 文件照原檔匯入，不自行轉檔或刪減；系統不支援時照實記錄。
- 題目照原文送出，每題只問一次、開新的對話，不開網路搜尋。
- 公布結果時一併列出題數、系統版本、使用的模型與設定。
- 以 AI 評審判分時，建議兩個不同的模型各自判分，判定不同的題目由人員複核。

## 授權

各資料夾授權不同，請見各自的 `LICENSE.md`：

- `drcd-rq/`：CC BY-SA 4.0。段落與原題取自 DRCD（台達電子，CC BY-SA 3.0），衍生內容依相同方式分享條款授權。
- `twse-revenue/`：資料以政府資料開放授權條款第 1 版提供（資料來源：臺灣證券交易所、證券櫃檯買賣中心）；題目、判分與工具為 CC BY 4.0。

repo 根目錄的說明文件（本檔、`LICENSE.md`、`CITATION.cff`）以 CC BY 4.0 授權。

## 引用

見 `CITATION.cff`；使用 `drcd-rq` 時請一併引用 DRCD。

## 回報問題

發現題目錯誤、資料處理問題或授權疑慮，請提出 Issue。

---

**English summary.** TW-RAG-Bench is a collection of public benchmarks for Traditional Chinese RAG systems. `drcd-rq` (CC BY-SA 4.0, built on DRCD) measures retrieval robustness to query rewrites (Simplified Chinese, Chinese numerals, full-width digits, ROC years, aliases) and hallucination on unanswerable questions. `twse-revenue` (data under the Open Government Data License v1; questions under CC BY 4.0) measures question answering over large spreadsheets with 40 questions whose answers are computed by included pandas code.
