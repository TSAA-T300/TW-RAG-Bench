# 授權

本資料集包含兩類內容，授權不同。

## 一、資料（兩份 xlsx、raw/）

- 來源：臺灣證券交易所「上市公司每月營業收入彙總表」（https://data.gov.tw/dataset/18420）、證券櫃檯買賣中心「上櫃公司每月營業收入彙總表」（https://data.gov.tw/dataset/56510），2026-11-28 下載。
- 授權：依政府資料開放平臺標示，以「政府資料開放授權條款－第 1 版」提供（https://data.gov.tw/license）。
- 使用時須標示出處：**資料來源：臺灣證券交易所、證券櫃檯買賣中心**。
- xlsx 由原始 CSV 轉換，僅將營收欄位轉為數值，內容未增刪（`tools/convert.py`）。資料內容以原機關公告為準；本資料集不代表原機關立場，也未經其審閱或認可。

## 二、題目、標準答案、判分方式、說明文件與工具

（questions/、evaluation/、tools/，以及 README.md、LICENSE.md、CHANGELOG.md）

- 著作人：TSAA-T300
- 授權：創用 CC 姓名標示 4.0 國際（CC BY 4.0）
  https://creativecommons.org/licenses/by/4.0/deed.zh-hant
- 標示方式範例：「上市櫃營收 Excel 問答集 v1.0（TWSE-REV-v1），TSAA-T300，CC BY 4.0；資料來源：臺灣證券交易所、證券櫃檯買賣中心」

## 三、免責

本資料集依現狀提供，不構成投資或財務建議。
