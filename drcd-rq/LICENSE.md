# 授權

本資料集整份以 **創用 CC 姓名標示－相同方式分享 4.0 國際（CC BY-SA 4.0）** 授權：
https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hant

## 姓名標示

使用、改作或再散布時，請同時標示：

1. **DRCD**：Delta Reading Comprehension Dataset，台達電子（Delta Electronics, Inc.），改編自維基百科，原以 CC BY-SA 3.0 發布。
   https://github.com/DRCKnowledgeTeam/DRCD
2. **本資料集**：DRCD 檢索穩健性測試集 v1.0（DRCD-RQ-v1），TSAA-T300。

標示方式範例：「DRCD-RQ-v1，TSAA-T300，CC BY-SA 4.0；基於 DRCD（台達電子，CC BY-SA 3.0）」

## 各部分來源

| 內容 | 來源 |
|---|---|
| `corpus/paragraphs/`、`questions/original.jsonl` | DRCD 測試集，未改動 |
| `questions/variants/`、`questions/alias.jsonl` | 由 DRCD 原題改寫（衍生著作） |
| `questions/unanswerable.jsonl`、`resources/`、`evaluation/`、`tools/`、說明文件 | TSAA-T300 撰寫 |

CC BY-SA 3.0 允許衍生著作以同條款的後續版本授權，故本資料集採 CC BY-SA 4.0。依相同方式分享條款，以本資料集改作的成果也須以 CC BY-SA 4.0（或相容條款）授權。

## 免責

本資料集依現狀提供。台達電子未參與、審閱或認可本資料集。題目與答案可能有錯誤，不構成任何專業意見。
