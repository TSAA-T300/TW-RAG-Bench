# 金融穩定報告圖表問答集 v1.0（FSR-Chart-v1）

Financial Stability Report Chart QA, version 1.0

用來評估知識庫問答系統能不能回答「答案只在圖表裡」的問題。文件是中央銀行《金融穩定報告》第 20 期（115 年 5 月）的 PDF 原檔，共 119 頁、大量長條圖、折線圖、圓餅圖與流程圖。圖多為點陣圖，軸標與數值不在 PDF 文字層；這份 PDF 的文字層還會遺失部分數字（例如 8.76% 抽成「.%」）。只抽取文字的系統，圖表題通常答不出來。

## 內容

```
documents/
  金融穩定報告（115年5月第20期）.pdf   119 頁，18.9 MB
questions/
  questions.jsonl   30 題（機器可讀）
  questions.md      30 題（閱讀用）
evaluation/         判分方式與 AI 評審提示詞
```

## 資料來源與授權

- **文件**：中央銀行《金融穩定報告》第 20 期（115 年 5 月），https://www.cbc.gov.tw/tw/cp-899-191320-e001b-1.html 。依中央銀行政府網站資料開放宣告，以「政府資料開放授權條款－第 1 版」提供（ https://data.gov.tw/license ），使用時須標示出處：**資料來源：中央銀行**。檔案未經修改（SHA-256 `3f9718e3716ab13d59312cdb3c6462c6cd291884f8928bf62bb5b62deca87497`）。
- **題目、標準答案、判分方式與說明文件**：TSAA-T300 撰寫，以 **CC BY 4.0** 授權（ https://creativecommons.org/licenses/by/4.0/deed.zh-hant ）。
- 本資料集不代表中央銀行立場，未經其審閱或認可；內容以原機關公告為準。

詳見 `LICENSE.md`。

## 題目（30 題）

| 類型（`kind`） | 題數 | 說明 |
|---|---|---|
| 圖表題（chart） | 25 | 答案只在圖中：讀取數值、比較高低、找出最大最小、看箭頭方向或分類 |
| 正文對照題（text） | 5 | 答案在正文或註腳；用來確認讀圖功能不會讓一般題變差 |

圖表種類：長條圖（含群組、堆疊、跨國比較）、折線圖、圓餅圖、圖內表格、流程圖與組織圖。

每題欄位：`id`、`kind`、`chart_type`、`page`（PDF 頁碼，從 1 起算）、`figure`（圖名）、`question`、`answer`、`key_points`（必要要點）、`optional_points`（加分要點）、`grading_notes`（可接受的說法與讀圖數值的容許範圍）、`text_check`（確認答案不在文字層的紀錄）。

## 怎麼測

1. 把 `documents/` 的 PDF 原檔匯入受測系統（不要拆頁、不要另外上傳截圖）。
2. 題目文字照原文送出，每題只問 1 次、每題開新的對話，不開網路搜尋。
3. 依 `evaluation/judging.md` 判分。

## 限制

- 題目由 AI 逐頁看圖出題，並以文字層搜尋確認圖表題的答案不在文字層；公開前另以獨立審閱逐題對照原圖核對（數值相近的圖另放大確認），未經金融專業人員審核。
- 只有 1 份文件、30 題，適合比較系統差異，不適合作為精確的正確率估計。
- 讀圖數值有目測誤差，容許範圍寫在各題 `grading_notes`。

## 引用

```
TSAA-T300（2026）。金融穩定報告圖表問答集 v1.0（FSR-Chart-v1）。
資料來源：中央銀行。
```

---

**English summary.** FSR-Chart-v1 tests whether RAG systems can answer questions whose answers appear only in charts. The document is the Central Bank of the Republic of China (Taiwan) Financial Stability Report No. 20 (May 2026), a 119-page PDF whose charts are mostly raster images; axis labels and values are absent from the text layer. 30 questions: 25 chart questions and 5 body-text control questions, each with required key points, optional points and grading notes (including tolerances for values read from charts). Document: Open Government Data License v1 (source: Central Bank of the R.O.C.); questions: CC BY 4.0.
