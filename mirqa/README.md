# 保險法規雜亂文件問答測試集 v1.0（MIRQA-v1）

Messy Insurance Regulation QA Benchmark, version 1.0

本資料集用來評估企業知識庫問答（RAG）系統在「又多、又像、又亂」的真實文件上的表現。文件全部來自金融監督管理委員會主管法規查詢系統的公開資料；題目、標準答案與判分標準由 TSAA-T300 撰寫並公開。

## 這份測試集在考什麼

一般 RAG 評測多半用整理好的短段落。企業實際的文件庫不是這樣：同一份規定有好幾個版本、附件格式五花八門、舊檔是掃描影像、很多文件標題幾乎一樣。這份測試集保留了這些情況，考的是：

| 能力 | 對應題型 |
|---|---|
| 在大量相似文件中找到「指定版本」 | 指定版本（12 題） |
| 讀條文對照表、總說明，回答修正內容與理由 | 修正理由（8 題） |
| 判斷規定是否已廢止、何時、依據什麼 | 廢止取代（6 題） |
| 找到現行規定的具體數字與條件 | 現行規定（7 題） |
| 讀 Excel、Word 附件裡的表格，必要時計數或比較 | 附件表格（8 題） |
| 讀沒有文字層的掃描 PDF（需要 OCR） | 掃描檔（2 題） |
| 文件裡查不到答案時，回答查無而不是編造 | 查無（5 題） |

共 48 題。題號 MIRQA-042、045 因出處文件未納入公開版而移除，其餘題號維持不變。

## 內容

```
documents/        485 份文件原檔（公開檔名，見下方「檔案處理」）
extracted_xml_office/  同一批文件的現代格式版本：只有 pdf／docx／xlsx（PDF 原檔照抄；HTML→PDF；doc、odt→docx；xls、ods→xlsx，以 LibreOffice 轉檔），給不支援舊格式的系統使用；對照表見 metadata/extracted_xml_office.csv
extracted_text/   每份文件的純文字版（以 pdftotext／LibreOffice 抽取，僅供核對引文；評測時請上傳 documents/ 或 extracted_xml_office/ 的檔案）
metadata/         manifest.csv／.jsonl：每份文件的來源網址、法規名稱、版本日期、SHA-256、是否有文字層
questions/        questions.jsonl（機器可讀）、questions.csv（試算表）、questions.md（閱讀用）
evaluation/       判分標準（judging.md）與 AI 評審提示詞（judge_prompt.md）
tools/            verify_evidence.py：核對每題引文是否逐字出現在文件中
```

### 文件組成

| 項目 | 數量 |
|---|---|
| 文件總數 | 485（約 65 MB） |
| 格式 | PDF 201、HTML 199、Excel 97（.xls）42、Word 97（.doc）35、odt 7、ods 1 |
| 種類 | 現行條文 130、歷史版本 69、附件 286 |
| 涵蓋法規與函令 | 130 部（其中 16 部附歷次修正版本） |
| 無文字層的掃描 PDF | 10 |

每題的標準答案都附「出處文件」與逐字引文（`evidence`），可用 `tools/verify_evidence.py` 核對。

## 來源與授權

- **文件**：取自金融監督管理委員會主管法規查詢系統（ https://law.fsc.gov.tw ）保險類，2026-11-30 下載。依金管會「網站資料開放宣告」，網站資料以「政府資料開放授權條款－第 1 版」提供，使用時須註明出處：**資料來源：金融監督管理委員會主管法規查詢系統**。各檔來源網址見 `metadata/manifest.csv`。
- **題目、標準答案、判分標準、說明文件與工具**：TSAA-T300 撰寫，以 **CC BY 4.0** 授權（https://creativecommons.org/licenses/by/4.0/deed.zh-hant）。
- 本測試集不代表金管會立場，也未經金管會審閱或認可。

詳見 `LICENSE.md`。

## 檔案處理（與網站原檔的差異）

為了公開，對網站原檔做了以下處理，其餘內容未改動：

1. **檔名**：網站的法規頁存成 HTML 時沒有有意義的檔名，改為「法規名稱（現行）」或「法規名稱（民國 X 年 X 月 X 日版）」；附件使用網站提供的原始檔名，網站未提供檔名的 24 份依檔案內容補上副檔名。法規頁為網站的「友善列印」版本，開頭含網站頁首與列印時間。
2. **排除第三方著作**：15 份由公會撰寫、經金管會備查或洽悉後附於網站的附件（例如公會函、範本、問答集、實務指引），不屬於政府機關著作，未納入公開版。
3. **遮罩個人資料**：3 份掃描 PDF 中的承辦人、紀錄人、代表人與與會人員姓名及電話，以黑框遮罩（比照網站 HTML 的遮蔽做法；會議主席與機關首長署名保留）。這 3 份重新點陣化為 200 dpi。
4. **清除作者屬性**：PDF、Word、Excel、odt／ods 的作者、建立者、最後儲存者等屬性已清除（不影響內容）。

因此 `documents/` 的 SHA-256 與網站原檔不同；manifest 記錄的是處理後檔案的雜湊值。

## 如何評測

詳見 `evaluation/judging.md`。摘要：

1. 把 485 份文件全部匯入受測系統，記錄哪些檔案被拒絕或解析失敗（這本身也是結果的一部分）。文件有兩個版本，請註明用哪一個：
   - `documents/`（原檔）：考「能否處理真實環境的舊格式」，例如 Word 97、Excel 97、odt。
   - `extracted_xml_office/`（現代格式）：只有 pdf／docx／xlsx，排除格式支援的差異，比較檢索與回答能力。掃描 PDF 在兩個版本都相同，仍需要 OCR。
2. 每題只問一次、每題開新的對話，不開網路搜尋。
3. 記錄回答、引用來源、回應時間，以及受測系統的版本、模型與設定。
4. 依 `evaluation/judging.md` 判分：每題的必要要點（`key_points`）全部具備才算答對，加分要點（`optional_points`）沒寫不扣分，個別題目的判定方式見判分說明（`grading_notes`）；查無題回答查無才算答對，編造具體內容算「亂編」。

建議同時公布：各題型答對數、查無題的亂編數、匯入失敗的檔案數。

## 限制

- **題目由 AI 輔助撰寫**：以 AI 依文件出題，引文以程式逐字比對、標準答案由 AI 對照原文核對；**未經保險或法規專業人員審核**。發現錯誤請回報（見下方）。
- **法規會更新**：標準答案以 2026-11-30 下載的文件為準，不代表最新法規。查詢現行法規請以主管機關公告為準。
- **題數有限**：48 題，各題型 2～12 題，適合比較系統之間的差異，不適合作為精確的正確率估計。
- **題目公開**：任何系統都可能針對這些題目調整。比較結果時請一併說明受測系統是否曾接觸本題庫。
- 部分 PDF 的文字層有缺陷（例如逗號被轉成其他字），這是原檔本身的情況，保留以反映真實環境。

## 引用

```
TSAA-T300（2026）。保險法規雜亂文件問答測試集 v1.0（MIRQA-v1）。
文件來源：金融監督管理委員會主管法規查詢系統。
```

機器可讀格式見 `CITATION.cff`。

## 回報問題與聯絡

發現標準答案錯誤、文件處理問題或授權疑慮，請在本測試集的發布頁面提出 Issue。

---

**English summary.** MIRQA-v1 is a public benchmark for enterprise RAG systems on messy, real-world documents: 485 files (PDF, HTML, legacy Word/Excel, ODF, 10 scanned PDFs without text layer) from the Financial Supervisory Commission (Taiwan) regulation database, insurance category, including multiple historical versions of the same regulation. It contains 48 Traditional Chinese questions across 7 types (specific version, amendment rationale, repeal, current rule, attachment tables, scanned documents, unanswerable). Documents are provided under the Open Government Data License, version 1.0 (attribution: Financial Supervisory Commission); questions, answers and rubrics by TSAA-T300 are licensed under CC BY 4.0. Questions were AI-assisted and machine-verified against the source text, but not reviewed by domain experts.
