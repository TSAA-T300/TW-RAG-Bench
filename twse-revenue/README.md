# 上市櫃營收 Excel 問答集 v1.0（TWSE-REV-v1）

TWSE/TPEx Monthly Revenue Spreadsheet QA, version 1.0

用來評估知識庫問答系統在「數字密集、列數多」的 Excel 上，回答加總、篩選、排名、跨列計算的能力。兩份表合計近 2,000 列；只檢索幾個片段的系統，通常只能答單格查詢，加總、排名、計數會算錯。標準答案全部由 pandas 程式算出，每題附計算程式。

## 內容

```
上市公司每月營業收入彙總表_115年10月.xlsx   1,091 列、33 個產業別
上櫃公司每月營業收入彙總表_115年10月.xlsx     898 列、28 個產業別
raw/              證交所、櫃買中心的原始 CSV
questions/
  questions.jsonl   40 題（機器可讀）
  questions.md      40 題（閱讀用）
evaluation/       判分方式與 AI 評審提示詞
tools/
  convert.py        由 raw/ 的 CSV 產生兩份 xlsx
  gen.py            重新產生題目與標準答案
  verify.py         逐題重跑計算程式，檢查與標準答案一致
```

## 資料來源與授權

| 檔案 | 原始資料 | 提供機關 | 資料集頁面 | 下載網址 |
|---|---|---|---|---|
| `上市公司每月營業收入彙總表_115年10月.xlsx` | 上市公司每月營業收入彙總表 | 臺灣證券交易所 | https://data.gov.tw/dataset/18420 | https://mopsfin.twse.com.tw/opendata/t187ap05_L.csv |
| `上櫃公司每月營業收入彙總表_115年10月.xlsx` | 上櫃公司每月營業收入彙總表 | 證券櫃檯買賣中心 | https://data.gov.tw/dataset/56510 | https://mopsfin.twse.com.tw/opendata/t187ap05_O.csv |

- **原始資料與 xlsx**：依政府資料開放平臺標示，以「政府資料開放授權條款－第 1 版」提供（ https://data.gov.tw/license ），使用時須標示出處：**資料來源：臺灣證券交易所、證券櫃檯買賣中心**。
- **題目、標準答案、判分方式、說明文件與工具**：TSAA-T300 撰寫，以 **CC BY 4.0** 授權（ https://creativecommons.org/licenses/by/4.0/deed.zh-hant ）。
- 下載日期 2026-11-28；出表日期 1151117，資料年月 11510（民國 115 年 10 月）。這兩份是每月更新、只保留最新一期的資料，日後重新下載會是其他月份，評測請使用本目錄的 xlsx。
- 轉換方式：原始 CSV（UTF-8 BOM）以 pandas 讀入，營收欄位轉數值後寫成 xlsx，內容未增刪（`tools/convert.py`）。
- 本資料集不代表證交所、櫃買中心立場，未經其審閱或認可；資料內容以原機關公告為準。

詳見 `LICENSE.md`。

## 檔案說明

兩檔欄位相同，工作表都叫 `營收彙總`，每列一家公司，**沒有小計或合計列**。

| 欄位 | 說明 |
|---|---|
| 出表日期 | 民國年月日，例 `1151117` |
| 資料年月 | 民國年月，例 `11510` = 115 年 10 月 |
| 公司代號、公司名稱、產業別 | 文字（讀取時公司代號請指定 `dtype=str`） |
| 營業收入-當月營收／上月營收／去年當月營收 | 新臺幣**千元** |
| 營業收入-上月比較增減(%)、營業收入-去年同月增減(%) | 百分比；前期為 0 時空白 |
| 累計營業收入-當月累計營收／去年累計營收 | 1～10 月累計，千元 |
| 累計營業收入-前期比較增減(%) | 百分比 |
| 備註 | 公司說明文字，`-` 表示無 |

部分證券商、投資公司的當月營收為**負數**（例如上櫃康和證 -1,085,504 千元），題目已註明照表上數字計算。

## 題目（40 題）

每題欄位：`id`、`question`、`answer`（含單位的字串）、`answer_value`（數字；排名列舉題為 null）、`type`、`pandas_code`（在本目錄執行，結果存於 `result`）、`file`（跨檔題以 `;` 分隔兩個檔名）。

| 題型 | 題數 | 說明 |
|---|---|---|
| 單格查詢 | 10 | 指定公司＋欄位，取一格 |
| 篩選後加總或平均 | 10 | 依產業別、名稱或條件篩選後加總或平均 |
| 排名 | 8 | 最高、最低、第 N 名、前三名 |
| 跨列計算 | 8 | 差額、占比、以合計數計算年增率，含 1 題跨兩檔 |
| 條件計數 | 4 | 符合條件的公司家數 |

數值慣例：金額為千元、四捨五入到整數；百分比四捨五入到小數第 2 位。

## 怎麼測

1. 把兩份 xlsx 匯入受測系統（不要先轉成其他格式或拆檔）。
2. 題目文字照原文送出，每題只問 1 次、每題開新的對話，不開網路搜尋。
3. 依 `evaluation/judging.md` 判分。

## 重現

```bash
pip install pandas openpyxl
python3 tools/verify.py      # 逐題重跑計算程式，與標準答案比對
python3 tools/convert.py     # 由 raw/ 重建 xlsx
python3 tools/gen.py         # 重新產生 questions/questions.jsonl
```

## 限制

- 題目由 AI 輔助設計，標準答案由程式計算並可重現；未經財會專業人員審核。40 題，各題型 4～10 題，適合比較系統差異，不適合作為精確的正確率估計。
- 只有一期資料；題目中的公司與數字只對應 115 年 10 月。

## 引用

```
TSAA-T300（2026）。上市櫃營收 Excel 問答集 v1.0（TWSE-REV-v1）。
資料來源：臺灣證券交易所、證券櫃檯買賣中心。
```

---

**English summary.** TWSE-REV-v1 is a spreadsheet QA benchmark for RAG systems: two Excel files of Taiwan listed (1,091 rows) and OTC (898 rows) companies' monthly revenue (October 2026 / ROC 115-10) and 40 questions covering cell lookup, filtered sums and averages, rankings, cross-row calculations and conditional counts. Every gold answer is computed by an included pandas snippet. Data: Open Government Data License v1 (TWSE, TPEx); questions and tools: CC BY 4.0.
